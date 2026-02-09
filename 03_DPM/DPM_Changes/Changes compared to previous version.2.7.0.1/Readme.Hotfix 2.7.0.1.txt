Hotfix 2.7.0.1

This hotfix corrects some errors (and potential improvements) that have been identified in the original release of the 2.7 Validation rules list, DPM, taxonomy, and related documentation. 

It is "Instance compatible" with 2.7.0.0 - in that XBRL instance file prepared for 2.7.0.0 will be structural valid against this taxonomy, with only a difference in the potential validation rule (i.e. XBRL assertion) results.

Artefacts included:

* Annotated table layout corrections for C 17.01.a
* Updated DPM database (note that sql scripts to perform the update are included in case useful)
* Corrected EBA Validation Rules spreadsheet
* Updated XBRL taxonomy - both as a "full" archive (FullTaxonomy.2.7.0.1.7z), and as a "Taxonomy package" (EBA_CRD_IV_XBRL_2.7_Reporting_Frameworks_2.7.0.1.zip which replaces EBA_CRD_IV_XBRL_2.7_Reporting_Frameworks_2.7.0.0.zip - may need files from updated www.eurofiling.info.zip file as well if used offline)

Includes the following updates and corrections:

Validation rule changes, corrections and rexpression [efcde3e] - "2.7.0.1 VR set"

	Many changes in the validation rule spreadsheet (marked last changed in "2.7.0.1")
		
	At the DPM level introduces a new group of records in ValidationRuleSet (with ValidationRuleSetCode) which indicate the validation rules now used, and new validation rule entries representing those rules where required.
	
	At the XBRL level involves in-place alteration of many validation rule files, and the module entry point schemas.
	

Correction [20171010]
	The 2.7.0.0 release of the EBA DPM materials omitted certain records from the mvCellLocation table of the DPM Database regarding the rows 0935,0936,0945, and 0946 of table C 17.01.a .

	(Consequently) the annotated templates omitted details of the datapoint associated with these rows.

	Corrected annotated templates for C 17.01.a and an illustrative update script to bring the published database to the updated form.

Correction [20171018]
	Mapping/implementation of the table prerequisities formula into the DPM DB and XBRL was incorrect for many FINREP rules. Specifically those with prerequisite formulae of the general form "A and (B or C)". This would lead to inappropriate rules triggering for a given report content.
	
	(note that as a side effect of this, rules v2818_m, v2819_m, v2820_m, and v2853_m are now correctly identified as cross-module rules (linking AE and FINREP), so are not assigned to specific modules via entries in the ValidationRuleSet table)

	Rules affected (DPM Database changes in ValidationRuleSet, and changes in FINREP XBRL "mod" (".xsd" and "find-prec") and "val" ("aset") files:
	v1034_m,v1037_m,v2781_m,v2782_m,v2783_m,v2784_m,v2785_m,v2786_m,v2787_m,v2788_m,v2789_m,v2790_m,v2791_m,v2792_m,v2793_m,v2794_m,v2795_m,v2796_m,v2797_m,v2798_m,v2799_m,v2800_m,v3018_m,v3019_m,v3020_m,v3021_m,v5170_m,v5171_m,v5172_m,v5173_m,v5174_m,v5175_m,v5176_m,v5177_m,v5178_m,v5179_m,v5180_m,v5181_m,v5182_m,v5183_m,v5250_m,v5251_m,v5252_m,v5253_m,v5254_m,v5255_m,v5256_m,v5257_m,v5258_m,v5259_m,v5260_m,v5261_m,v5262_m,v5263_m,v5332_m,v5333_m,v5334_m,v5335_m,v5336_m,v5337_m,v5338_m,v5339_m,v5340_m,v5341_m,v5342_m,v5343_m,v5344_m,v5345_m,v5346_m,v5347_m,v5348_m,v5349_m,v5385_m,v5386_m,v5387_m,v5388_m,v5389_m,v5390_m,v5391_m,v5392_m,v5393_m,v5394_m,v5395_m,v5396_m,v5397_m,v5398_m,v5399_m,v5400_m,v5401_m,v5402_m,v5403_m,v5404_m,v5405_m,v5406_m,v5407_m,v5408_m,v5409_m,v5410_m,v5411_m,v5412_m,v5413_m,v5414_m,v5415_m,v5416_m,v5417_m,v5418_m,v5419_m,v5420_m,v5421_m,v5422_m,v5423_m,v5424_m,v5434_m,v5435_m,v5436_m,v5437_m,v5438_m,v5439_m,v5440_m,v5441_m,v5442_m,v5443_m,v5444_m,v5445_m,v5446_m,v5447_m,v5462_m,v5463_m,v5464_m,v5465_m,v5466_m,v5467_m,v5468_m,v5469_m,v5470_m,v5471_m,v5472_m,v5473_m,v5474_m,v5475_m,v5476_m,v5477_m,v5478_m,v5479_m,v5480_m,v5481_m,v5482_m,v5483_m,v5484_m,v5485_m,v5486_m,v5487_m,v5488_m,v5489_m,v5504_m,v5505_m,v5506_m,v5507_m,v5508_m,v5509_m,v5510_m,v5511_m,v5512_m,v5513_m,v5514_m,v5515_m,v5516_m,v5517_m,v5518_m,v5519_m,v5520_m,v5521_m,v5522_m,v5523_m,v5524_m,v5525_m,v5526_m,v5527_m,v5528_m,v5529_m,v5530_m,v5531_m,v5532_m,v5533_m,v5534_m,v5535_m,v5536_m,v5537_m,v5538_m,v5539_m,v6030_m,v6031_m,v6032_m,v6033_m,v6034_m,v6035_m,v6036_m,v6037_m,v6038_m,v6053_m


Correction [bb108c3]
	"Precondition not applied for e4887_e and e4888_e"

	Certain problematic (non-)existence rules which had incorrect precondition expressions (and so triggered even when the relevant templatees were not reported) have been corrected. They are now implemented as value assertions instead, using a 'pivot variable' to force evaluation (in line with the approach taken by recent versions of DPM Architect).
	
	May require the use of updated Eurofiling files (schema location hints for aspect-cover-filter.xsd)
	
	Affects (XBRL taxonomy representation of) rules e4887_e, e4888_e, e4891_n-e4902_n
	As a result rules e4887_e and e4888_e can be reactivated.
	
Correction [db1f907fc3a0]
	(Existence) ValidationRules for the tables C 00.01, F 00.01 etc. which should have had prerequisite formula written with square brackets (e.g. "[C 00.01]")  to indicate that the rule should be run for any module notionally containing the template (i.e. whether or not the template was actually reported in an instance) were written with round brackets ("(C 00.1)") instead.

	affects Validation rule spreadsheet & DPM database for e4427_e,e4428_e,e4429_e,e4430_e,e4431_e,e4432_e,e4433_e,e4437_e,v4438_c,v4439_c
	
	Corrected erroneous reactivation date for v3083_m in 2.5 sheet of validation spreadsheet (rule is still deactivated in 2.5)

Technical Adjustment [c6e1b1b]

	Adjusts
	a) the handling of "scope" ordinates and their mapping to "cover=false" or "cover=true" in formula
	b) the process for assessing whether rule implementations can be reused from previous taxonomies
	
	However note that although this corrects the underlying problem that caused the *very* broken implementation of v0340 and v0492 in 2.7, both those rules are actually *still* not usable and will remain deactivated, due to modelling issues with one of their columns (not matching between tables).
	
	The more detailed assessment of rules for linking means that more rules could potentially be linked to their 2.6 implementations, however changes to and rexpression of rules under the main 2.7.0.1 changes  (see [efcde3e]) largely outweigh this.
	
	There are also various changes to other rule xml files, which have no practical impact. These 'correct' previously "dangling" cover=false properties. "Dangling" here meaning they apply to only one variable in an expressoin, and that aspect is covered for all the other variables, such that no implicit matching can actually take place, so will have had no effect on the XBRL evaluation level.


