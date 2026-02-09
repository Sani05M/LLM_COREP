import sys
import os
import warnings
import logging

# Suppress all technical logs before importing any libraries
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
os.environ['TRANSFORMERS_VERBOSITY'] = 'error'
os.environ['TOKENIZERS_PARALLELISM'] = 'false'
os.environ['HF_HUB_DISABLE_PROGRESS_BARS'] = '1'
os.environ['HF_HUB_DISABLE_SYMLINKS_WARNING'] = '1'
os.environ['HF_HUB_DISABLE_EXPERIMENTAL_WARNING'] = '1'

# Configure logging to suppress technical noise
logging.basicConfig(level=logging.ERROR, format='%(message)s')
logging.getLogger('transformers').setLevel(logging.CRITICAL)
logging.getLogger('sentence_transformers').setLevel(logging.CRITICAL)
logging.getLogger('torch').setLevel(logging.CRITICAL)
logging.getLogger('faiss').setLevel(logging.CRITICAL)
logging.getLogger('urllib3').setLevel(logging.CRITICAL)
logging.getLogger('filelock').setLevel(logging.CRITICAL)
logging.getLogger('huggingface_hub').setLevel(logging.CRITICAL)
logging.getLogger('huggingface_hub.utils._http').setLevel(logging.CRITICAL)

# Suppress warnings
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')

# Aggressively suppress tqdm progress bars
from tqdm import tqdm
from functools import partialmethod
tqdm.__init__ = partialmethod(tqdm.__init__, disable=True)

from .config import RULEBOOK_DIR, TEMPLATES_DIR, APP_TITLE
from .loaders import DocumentLoader
from .chunking import TextChunker
from .vector_store import VectorStore
from .retriever import Retriever
from .llm_engine import LLMEngine
from .validator import Validator
from .renderer import Renderer
from .audit_log import AuditLog

def main():
    renderer = Renderer()
    renderer.render_header()
    
    # Initialize components
    vector_store = VectorStore()
    loader = DocumentLoader([RULEBOOK_DIR, TEMPLATES_DIR])
    chunker = TextChunker()
    engine = LLMEngine()
    validator = Validator()
    audit_log = AuditLog()
    
    # Check if index exists, otherwise create it (silent loading)
    if not vector_store.load():
        try:
            documents = loader.load_all()
            if not documents:
                renderer.render_error("No regulatory documents found in 01_RULEBOOKS_PRA or 02_COREP_TEMPLATES_AND_INSTRUCTIONS.")
                sys.exit(1)
                
            chunks = chunker.chunk_documents(documents)
            vector_store.create_index(chunks)
        except Exception as e:
            # Check if metadata was at least saved before the error
            if vector_store.metadata:
                renderer.render_error(f"Partial Initialization: {e}")
            else:
                renderer.render_error(f"Initialization Failed: {e}")
                sys.exit(1)
    
    # Show success message after loading
    renderer.render_loading_success()

    retriever = Retriever(vector_store)
    
    while True:
        try:
            renderer.console.print("\n[bold cyan]How can I assist you with COREP reporting today?[/bold cyan]")
            query = input("Question: ").strip()
            if query.lower() in ['exit', 'quit', 'q']:
                break
            
            scenario = input("Scenario (optional): ").strip()
            if not scenario:
                scenario = "No scenario provided."
            
            renderer.render_info("Retrieving relevant regulatory text...")
            context = retriever.retrieve(query)
            
            renderer.render_info("Generating COREP guidance...")
            response = engine.process_query(query, scenario, context)
            
            validation_flags = validator.validate_response(response)
            
            # Check if question is out-of-scope and display appropriate message
            if response.template == "Not applicable":
                renderer.render_response(response, validation_flags=[])
                renderer.render_out_of_scope_note()
            else:
                renderer.render_response(response, validation_flags)

            
            # Log the interaction (Pydantic V2 model_dump)
            audit_log.log(query, response.model_dump())
            
        except KeyboardInterrupt:
            break
        except RuntimeError as e:
            if "insufficient_quota" in str(e).lower():
                renderer.render_error("Reasoning Engine Offline: Groq API Quota Exhausted.")
                renderer.render_info("Retrieved Regulatory Context for your reference:")
                renderer.render_context(context)
            else:
                renderer.render_error(f"Reasoning Error: {e}")
        except Exception as e:
            renderer.render_error(f"An unexpected error occurred: {e}")
            
    renderer.render_info("Thank you for using the COREP Assistant. Goodbye!")

if __name__ == "__main__":
    main()
