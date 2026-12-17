=============
Corpus errors
=============

Here are listed errors that rise from the files in corpus.

For the knowledge base, the errors on this page are output examples from validators or drafts of error objects ready to be defined for the knowledge base. The defining of error for the knowledge base, or raisin-picking, means picking (by hand) meaninful sections from the outputs as error messages. Validator, its version and the defined error message specify a problem in the knowledge base. The problem can later be analysed and solved.

.. contents:: Validators
   :local:
   :depth: 1



.. _DBPTK Developer 4.0.0-DPRES:

DBPTK Developer 4.0.0-DPRES
---------------------------


.. contents:: Files:
   :local:
   :depth: 1


.. _DBPTK Developer-4.0.0-DPRES-file-scraper/cdbc63c6-b217-4a0a-bcd6-06fc045a2f6c:

:ref:`file-scraper/cdbc63c6-b217-4a0a-bcd6-06fc045a2f6c`
........................................................


**Validator output:**


.. code::


   Validator returned error.
         Validate SIARD at '/corpus/file-scraper/tests/data/application_x-siard/invalid_2.1.1_schema_errors.siard'
         ## Parameters
   
   **Import module:** validate-siard
   - file = /corpus/file-scraper/tests/data/application_x-siard/invalid_2.1.1_schema_errors.siard
   - report = /usr/share/java/dbptk-developer/dbptk-validation-reporter-invalid_2.1.1_schema_errors-20261208124911915.txt
   
         Start validation
         Start validation of: 4.1 - Construction of the SIARD archive file
         4.1 - Construction of the SIARD archive file
         G_4.1-1: [OK]
         	G_4.1-1: [OK]
         G_4.1-2: [OK]
         	G_4.1-2: [OK]
         G_4.1-3: [OK]
         	G_4.1-3: [OK]
         G_4.1-4: [OK]
         	G_4.1-4: [OK]
         G_4.1-5: [OK]
         	G_4.1-5: [OK]
         Construction of the SIARD archive file [PASSED]
         Construction of the SIARD archive file [PASSED]
         
         Start validation of: 4.2 - Structure of the SIARD archive file
         4.2 - Structure of the SIARD archive file
         P_4.2-1: [OK]
         	P_4.2-1: [OK]
         P_4.2-2: [OK]
         	P_4.2-2: [OK]
         P_4.2-3: [OK]
         	P_4.2-3: [OK]
         P_4.2-4: [OK]
         	P_4.2-4: [OK]
         P_4.2-5: [OK]
         	P_4.2-5: [OK]
         P_4.2-6: [OK]
         	P_4.2-6: [OK]
         Structure of the SIARD archive file [PASSED]
         Structure of the SIARD archive file [PASSED]
         
         Start validation of: 4.3 - Correspondence between metadata and table data
         4.3 - Correspondence between metadata and table data
         P_4.3-1: [OK]
         	P_4.3-1: [OK]
         P_4.3-2: [OK]
         	P_4.3-2: [OK]
         P_4.3-3: [ERROR]
         Correspondence between metadata and table data [FAILED]
         	P_4.3-3: [ERROR] - The data type information on the column definitions in metadata.xml must be identical to that in the corresponding table[number].xsd file - For 'INTEGER' type expected 'xs:integer' but found 'xs:string' in c2 at content/schema1/table1/table1.xsd
         Correspondence between metadata and table data [FAILED]
         
         Start validation of: 5.0 - Requirements for metadata
         5.0 - Requirements for metadata
         M_5.0-1: [OK]
         	M_5.0-1: [OK]
         Requirements for metadata [PASSED]
         
         Requirements for metadata [PASSED]
         Start validation of: 5.1 - Database level metadata
         5.1 - Database level metadata
         M_5.1-1-1: [OK]
         	M_5.1-1-1: [OK]
         A_M_5.1-1-1: [OK]
         	A_M_5.1-1-1: [OK]
         M_5.1-1-2: [OK]
         	M_5.1-1-2: [OK]
         A_M_5.1-1-3: [OK]
         	A_M_5.1-1-3: [OK]
         A_M_5.1-1-4: [OK]
         	A_M_5.1-1-4: [OK]
         A_M_5.1-1-5: [OK]
         	A_M_5.1-1-5: [OK]
         M_5.1-1-6: [OK]
         	M_5.1-1-6: [OK]
         A_M_5.1-1-7: [OK]
         	A_M_5.1-1-7: [OK]
         M_5.1-1-10: [OK]
         	M_5.1-1-10: [OK]
         A_M_5.1-1-10: [OK]
         	A_M_5.1-1-10: [OK]
         M_5.1-1-16: [OK]
         	M_5.1-1-16: [OK]
         M_5.1-1-17: [OK]
         	M_5.1-1-17: [OK]
         Database level metadata [PASSED]
         
         Database level metadata [PASSED]
         Start validation of: 5.2 - Schema level metadata
         5.2 - Schema level metadata
         M_5.2-1-1: [OK]
         	M_5.2-1-1: [OK]
         A_M_5.2-1-1: [OK]
         	A_M_5.2-1-1: [OK]
         M_5.2-1-2: [OK]
         	M_5.2-1-2: [OK]
         A_M_5.2-1-2: [OK]
         	A_M_5.2-1-2: [OK]
         	A_M_5.2-1-4: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC
         A_M_5.2-1-4: [OK]
         	A_M_5.2-1-4: [OK]
         Schema level metadata [PASSED]
         
         Schema level metadata [PASSED]
         Start validation of: 5.3 - Type level metadata
         5.3 - Type level metadata
         	M_5.3-1: [SKIPPED] - Database has no types
         M_5.3-1: [SKIPPED]
         Type level metadata [PASSED]
         
         Type level metadata [PASSED]
         Start validation of: 5.4 - Attribute level metadata
         5.4 - Attribute level metadata
         	M_5.4-1: [SKIPPED] - Database has no attributes
         M_5.4-1: [SKIPPED]
         Attribute level metadata [PASSED]
         
         Attribute level metadata [PASSED]
         Start validation of: 5.5 - Table level metadata
         5.5 - Table level metadata
         M_5.5-1-1: [OK]
         	M_5.5-1-1: [OK]
         A_M_5.5-1-1: [OK]
         	A_M_5.5-1-1: [OK]
         M_5.5-1-2: [OK]
         	M_5.5-1-2: [OK]
         	A_M_5.5-1-3: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons
         A_M_5.5-1-3: [OK]
         	A_M_5.5-1-3: [OK]
         M_5.5-1-4: [OK]
         	M_5.5-1-4: [OK]
         M_5.5-1-10: [OK]
         	M_5.5-1-10: [OK]
         Table level metadata [PASSED]
         
         Table level metadata [PASSED]
         Start validation of: 5.6 - Column level metadata
         5.6 - Column level metadata
         M_5.6-1-1: [OK]
         	M_5.6-1-1: [OK]
         A_M_5.6-1-2: [OK]
         	A_M_5.6-1-2: [OK]
         M_5.6-1-3: [OK]
         	M_5.6-1-3: [OK]
         	[NOTICE] - Different data types used [VARCHAR, INTEGER]- 
         	A_M_5.6-1-12: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons/column:ID
         	A_M_5.6-1-12: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons/column:First Name
         	A_M_5.6-1-12: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons/column:Surname
         A_M_5.6-1-12: [OK]
         	A_M_5.6-1-12: [OK]
         Column level metadata [PASSED]
         
         Column level metadata [PASSED]
         Start validation of: 5.7 - Field level metadata
         5.7 - Field level metadata
         	M_5.7-1: [SKIPPED] - Database has no fields
         M_5.7-1: [SKIPPED]
         Field level metadata [PASSED]
         
         Field level metadata [PASSED]
         Start validation of: 5.8 - Primary Key level metadata
         5.8 - Primary Key level metadata
         M_5.8-1-1: [OK]
         	M_5.8-1-1: [OK]
         A_M_5.8-1-1: [OK]
         	A_M_5.8-1-1: [OK]
         M_5.8-1-2: [OK]
         	M_5.8-1-2: [OK]
         A_M_5.8-1-2: [OK]
         	A_M_5.8-1-2: [OK]
         	A_M_5.8-1-3: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons/candidateKey:SYS_PK_10368
         A_M_5.8-1-3: [OK]
         	A_M_5.8-1-3: [OK]
         Primary Key level metadata [PASSED]
         
         Primary Key level metadata [PASSED]
         Start validation of: 5.9 - Foreign Key level metadata
         5.9 - Foreign Key level metadata
         	M_5.9-1: [SKIPPED] - Database has no foreign keys
         M_5.9-1: [SKIPPED]
         Foreign Key level metadata [PASSED]
         
         Foreign Key level metadata [PASSED]
         Start validation of: 5.10 - Reference level metadata
         5.10 - Reference level metadata
         	5.10: [SKIPPED] - Database has no foreign keys and references
         5.10: [SKIPPED]
         Reference level metadata [PASSED]
         
         Reference level metadata [PASSED]
         Start validation of: 5.11 - Candidate Key level metadata
         5.11 - Candidate Key level metadata
         M_5.11-1-1: [OK]
         	M_5.11-1-1: [OK]
         A_M_5.11-1-1: [OK]
         	A_M_5.11-1-1: [OK]
         M_5.11-1-2: [OK]
         	M_5.11-1-2: [OK]
         A_M_5.11-1-2: [OK]
         	A_M_5.11-1-2: [OK]
         	A_M_5.11-1-3: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons/candidateKey:SYS_IDX_SYS_PK_10368_10369
         A_M_5.11-1-3: [OK]
         	A_M_5.11-1-3: [OK]
         Candidate Key level metadata [PASSED]
         
         Candidate Key level metadata [PASSED]
         Start validation of: 5.12 - Check constraint level metadata
         5.12 - Check constraint level metadata
         	M_5.12-1: [SKIPPED] - Database has no check constraint
         M_5.12-1: [SKIPPED]
         Check constraint level metadata [PASSED]
         
         Check constraint level metadata [PASSED]
         Start validation of: 5.13 - Trigger level metadata
         5.13 - Trigger level metadata
         	M_5.13-1: [SKIPPED] - Database has no triggers
         M_5.13-1: [SKIPPED]
         Trigger level metadata [PASSED]
         
         Trigger level metadata [PASSED]
         Start validation of: 5.14 - View level metadata
         5.14 - View level metadata
         	M_5.14-1: [SKIPPED] - Database has no view
         M_5.14-1: [SKIPPED]
         View level metadata [PASSED]
         
         View level metadata [PASSED]
         Start validation of: 5.15 - Routine level metadata
         5.15 - Routine level metadata
         	M_5.15-1: [SKIPPED] - Database has no routine
         M_5.15-1: [SKIPPED]
         Routine level metadata [PASSED]
         
         Routine level metadata [PASSED]
         Start validation of: 5.16 - Parameter level metadata
         5.16 - Parameter level metadata
         	M_5.16-1: [SKIPPED] - Database has no parameters
         M_5.16-1: [SKIPPED]
         Parameter level metadata [PASSED]
         
         Parameter level metadata [PASSED]
         Start validation of: 5.17 - User level metadata
         5.17 - User level metadata
         M_5.17-1-1: [OK]
         	M_5.17-1-1: [OK]
         A_M_5.17-1-1: [OK]
         	A_M_5.17-1-1: [OK]
         A_M_5.17-1-2: [OK]
         	A_M_5.17-1-2: [OK]
         User level metadata [PASSED]
         
         User level metadata [PASSED]
         Start validation of: 5.18 - Role level metadata
         5.18 - Role level metadata
         	M_5.18-1: [SKIPPED] - Database has no roles
         M_5.18-1: [SKIPPED]
         Role level metadata [PASSED]
         
         Role level metadata [PASSED]
         Start validation of: 5.19 - Privilege level metadata
         5.19 - Privilege level metadata
         	M_5.19-1: [SKIPPED] - Database has no privileges
         M_5.19-1: [SKIPPED]
         Privilege level metadata [PASSED]
         
         Privilege level metadata [PASSED]
         Start validation of: T_6.0 - Requirements for table data
         Requirements for table data T_6.0-2: [START] - Validating XML against XSD
         content/schema1/table1/table1.xml
         Requirements for table data T_6.0-2: [FINISH] - Validating XML against XSD
         T_6.0-2: [OK]
         	T_6.0-2: [OK]
         T_6.0 - Requirements for table data
         Requirements for table data T_6.0-1: [START] - Validating Primary Keys
         content/schema1/table1/table1.xml
         content/schema1/table1/table1.xml [OK]
         Requirements for table data T_6.0-1: [FINISH] - Validating Primary Keys
         Requirements for table data T_6.0-1: [START] - Validating Foreign Keys
         content/schema1/table1/table1.xml
         content/schema1/table1/table1.xml [OK]
         Requirements for table data T_6.0-1: [FINISH] - Validating Foreign Keys
         T_6.0-1: [OK]
         	T_6.0-1: [OK]
         Requirements for table data A_T_6.0-1-1: [START] - Validating foreign key null values
         Requirements for table data A_T_6.0-1-1: [FINISH] - Validating foreign key null values
         A_T_6.0-1-1: [OK]
         	A_T_6.0-1-1: [OK]
         Requirements for table data A_T_6.0-1-2: [START] - Validating data type
         content/schema1/table1/table1.xml
         	A_T_6.0-1-2: [ERROR] - Data type invalid - John is not in conformity with 'INTEGER' type in content/schema1/table1/table1.xml
         	A_T_6.0-1-2: [ERROR] - Data type invalid - Jane is not in conformity with 'INTEGER' type in content/schema1/table1/table1.xml
         content/schema1/table1/table1.xml [ERROR]
         Requirements for table data A_T_6.0-1-2: [FINISH] - Validating data type
         A_T_6.0-1-2: [ERROR]
         Requirements for table data [FAILED]
         	A_T_6.0-1-2: [ERROR]
         Requirements for table data [FAILED]
         
         Start validation of: T_6.1 - Table schema definition
         T_6.1 - Table schema definition
         T_6.1-1: [OK]
         	T_6.1-1: [OK]
         T_6.1-2: [OK]
         	T_6.1-2: [OK]
         T_6.1-3: [OK]
         	T_6.1-3: [OK]
         T_6.1-4: [OK]
         	T_6.1-4: [OK]
         Table schema definition [PASSED]
         Table schema definition [PASSED]
         
         Start validation of: T_6.3 - Date and timestamp data cells
         T_6.3 - Date and timestamp data cells
         T_6.3-1: [OK]
         	T_6.3-1: [OK]
         Date and timestamp data cells [PASSED]
         Date and timestamp data cells [PASSED]
         
         Start validation of: T_6.4 - Table data
         T_6.4 - Table data
         T_6.4-1: [OK]
         	T_6.4-1: [OK]
         Table data T_6.4-2: [START] - Validating row elements
         content/schema1/table1/table1.xml
         content/schema1/table1/table1.xml [OK]
         Table data T_6.4-2: [FINISH] - Validating row elements
         T_6.4-2: [OK]
         	T_6.4-2: [OK]
         T_6.4-4: [SKIPPED]
         	T_6.4-4: [SKIPPED] - Optional
         T_6.4-5: [OK]
         	T_6.4-5: [OK]
         Table data [PASSED]
         Table data [PASSED]
         
         Number of requirements passed [25]
         Number of sub-requirements ok [65]
         Number of requirements failed [2]
         Number of errors [4]
         Number of warnings [7]
         Number of requirements skipped [13]
         Validation process finished the SIARD is not valid.
         A report with a listing of information  about the individual validations could not be generated, please submit a bug report to help us fix this.
         Validate SIARD took 0m 2s to complete.
         Log files and migration reports were saved in /usr/share/java/dbptk-developer
         Troubleshooting information can be found at https://github.com/keeps/dbptk-developer/wiki/Troubleshooting
         Please report any problems at https://github.com/keeps/dbptk-developer/issues/new



----

.. _DBPTK Developer-4.0.0-DPRES-corpus/file/fd931350-2e74-43bd-9e50-bd5e731fc07f:

:ref:`corpus/file/fd931350-2e74-43bd-9e50-bd5e731fc07f`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
         Validate SIARD at '/corpus/file-scraper/tests/data/application_x-siard/invalid_2.2_schema_errors.siard'
         ## Parameters
   
   **Import module:** validate-siard
   - file = /corpus/file-scraper/tests/data/application_x-siard/invalid_2.2_schema_errors.siard
   - report = /usr/share/java/dbptk-developer/dbptk-validation-reporter-invalid_2.2_schema_errors-20261208124918354.txt
   
         Start validation
         Start validation of: 4.1 - Construction of the SIARD archive file
         4.1 - Construction of the SIARD archive file
         G_4.1-1: [OK]
         	G_4.1-1: [OK]
         G_4.1-2: [OK]
         	G_4.1-2: [OK]
         G_4.1-3: [OK]
         	G_4.1-3: [OK]
         G_4.1-4: [OK]
         	G_4.1-4: [OK]
         G_4.1-5: [OK]
         	G_4.1-5: [OK]
         Construction of the SIARD archive file [PASSED]
         Construction of the SIARD archive file [PASSED]
         
         Start validation of: 4.2 - Structure of the SIARD archive file
         4.2 - Structure of the SIARD archive file
         P_4.2-1: [OK]
         	P_4.2-1: [OK]
         P_4.2-2: [OK]
         	P_4.2-2: [OK]
         P_4.2-3: [OK]
         	P_4.2-3: [OK]
         P_4.2-4: [OK]
         	P_4.2-4: [OK]
         P_4.2-5: [OK]
         	P_4.2-5: [OK]
         P_4.2-6: [OK]
         	P_4.2-6: [OK]
         Structure of the SIARD archive file [PASSED]
         Structure of the SIARD archive file [PASSED]
         
         Start validation of: 4.3 - Correspondence between metadata and table data
         4.3 - Correspondence between metadata and table data
         P_4.3-1: [OK]
         	P_4.3-1: [OK]
         P_4.3-2: [OK]
         	P_4.3-2: [OK]
         P_4.3-3: [ERROR]
         Correspondence between metadata and table data [FAILED]
         	P_4.3-3: [ERROR] - The data type information on the column definitions in metadata.xml must be identical to that in the corresponding table[number].xsd file - For 'INTEGER' type expected 'xs:integer' but found 'xs:string' in c2 at content/schema1/table1/table1.xsd
         Correspondence between metadata and table data [FAILED]
         
         Start validation of: 5.0 - Requirements for metadata
         5.0 - Requirements for metadata
         M_5.0-1: [OK]
         	M_5.0-1: [OK]
         Requirements for metadata [PASSED]
         
         Requirements for metadata [PASSED]
         Start validation of: 5.1 - Database level metadata
         5.1 - Database level metadata
         M_5.1-1-1: [OK]
         	M_5.1-1-1: [OK]
         A_M_5.1-1-1: [OK]
         	A_M_5.1-1-1: [OK]
         M_5.1-1-2: [OK]
         	M_5.1-1-2: [OK]
         A_M_5.1-1-3: [OK]
         	A_M_5.1-1-3: [OK]
         A_M_5.1-1-4: [OK]
         	A_M_5.1-1-4: [OK]
         A_M_5.1-1-5: [OK]
         	A_M_5.1-1-5: [OK]
         M_5.1-1-6: [OK]
         	M_5.1-1-6: [OK]
         A_M_5.1-1-7: [OK]
         	A_M_5.1-1-7: [OK]
         M_5.1-1-10: [OK]
         	M_5.1-1-10: [OK]
         A_M_5.1-1-10: [OK]
         	A_M_5.1-1-10: [OK]
         M_5.1-1-16: [OK]
         	M_5.1-1-16: [OK]
         M_5.1-1-17: [OK]
         	M_5.1-1-17: [OK]
         Database level metadata [PASSED]
         
         Database level metadata [PASSED]
         Start validation of: 5.2 - Schema level metadata
         5.2 - Schema level metadata
         M_5.2-1-1: [OK]
         	M_5.2-1-1: [OK]
         A_M_5.2-1-1: [OK]
         	A_M_5.2-1-1: [OK]
         M_5.2-1-2: [OK]
         	M_5.2-1-2: [OK]
         A_M_5.2-1-2: [OK]
         	A_M_5.2-1-2: [OK]
         	A_M_5.2-1-4: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC
         A_M_5.2-1-4: [OK]
         	A_M_5.2-1-4: [OK]
         Schema level metadata [PASSED]
         
         Schema level metadata [PASSED]
         Start validation of: 5.3 - Type level metadata
         5.3 - Type level metadata
         	M_5.3-1: [SKIPPED] - Database has no types
         M_5.3-1: [SKIPPED]
         Type level metadata [PASSED]
         
         Type level metadata [PASSED]
         Start validation of: 5.4 - Attribute level metadata
         5.4 - Attribute level metadata
         	M_5.4-1: [SKIPPED] - Database has no attributes
         M_5.4-1: [SKIPPED]
         Attribute level metadata [PASSED]
         
         Attribute level metadata [PASSED]
         Start validation of: 5.5 - Table level metadata
         5.5 - Table level metadata
         M_5.5-1-1: [OK]
         	M_5.5-1-1: [OK]
         A_M_5.5-1-1: [OK]
         	A_M_5.5-1-1: [OK]
         M_5.5-1-2: [OK]
         	M_5.5-1-2: [OK]
         	A_M_5.5-1-3: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons
         A_M_5.5-1-3: [OK]
         	A_M_5.5-1-3: [OK]
         M_5.5-1-4: [OK]
         	M_5.5-1-4: [OK]
         M_5.5-1-10: [OK]
         	M_5.5-1-10: [OK]
         Table level metadata [PASSED]
         
         Table level metadata [PASSED]
         Start validation of: 5.6 - Column level metadata
         5.6 - Column level metadata
         M_5.6-1-1: [OK]
         	M_5.6-1-1: [OK]
         A_M_5.6-1-2: [OK]
         	A_M_5.6-1-2: [OK]
         M_5.6-1-3: [OK]
         	M_5.6-1-3: [OK]
         	[NOTICE] - Different data types used [VARCHAR, INTEGER]- 
         	A_M_5.6-1-12: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons/column:ID
         	A_M_5.6-1-12: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons/column:First Name
         	A_M_5.6-1-12: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons/column:Surname
         A_M_5.6-1-12: [OK]
         	A_M_5.6-1-12: [OK]
         Column level metadata [PASSED]
         
         Column level metadata [PASSED]
         Start validation of: 5.7 - Field level metadata
         5.7 - Field level metadata
         	M_5.7-1: [SKIPPED] - Database has no fields
         M_5.7-1: [SKIPPED]
         Field level metadata [PASSED]
         
         Field level metadata [PASSED]
         Start validation of: 5.8 - Primary Key level metadata
         5.8 - Primary Key level metadata
         M_5.8-1-1: [OK]
         	M_5.8-1-1: [OK]
         A_M_5.8-1-1: [OK]
         	A_M_5.8-1-1: [OK]
         M_5.8-1-2: [OK]
         	M_5.8-1-2: [OK]
         A_M_5.8-1-2: [OK]
         	A_M_5.8-1-2: [OK]
         	A_M_5.8-1-3: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons/candidateKey:SYS_PK_10368
         A_M_5.8-1-3: [OK]
         	A_M_5.8-1-3: [OK]
         Primary Key level metadata [PASSED]
         
         Primary Key level metadata [PASSED]
         Start validation of: 5.9 - Foreign Key level metadata
         5.9 - Foreign Key level metadata
         	M_5.9-1: [SKIPPED] - Database has no foreign keys
         M_5.9-1: [SKIPPED]
         Foreign Key level metadata [PASSED]
         
         Foreign Key level metadata [PASSED]
         Start validation of: 5.10 - Reference level metadata
         5.10 - Reference level metadata
         	5.10: [SKIPPED] - Database has no foreign keys and references
         5.10: [SKIPPED]
         Reference level metadata [PASSED]
         
         Reference level metadata [PASSED]
         Start validation of: 5.11 - Candidate Key level metadata
         5.11 - Candidate Key level metadata
         M_5.11-1-1: [OK]
         	M_5.11-1-1: [OK]
         A_M_5.11-1-1: [OK]
         	A_M_5.11-1-1: [OK]
         M_5.11-1-2: [OK]
         	M_5.11-1-2: [OK]
         A_M_5.11-1-2: [OK]
         	A_M_5.11-1-2: [OK]
         	A_M_5.11-1-3: [WARNING] - The description element does not exist - metadata.xml schema:PUBLIC/table:Persons/candidateKey:SYS_IDX_SYS_PK_10368_10369
         A_M_5.11-1-3: [OK]
         	A_M_5.11-1-3: [OK]
         Candidate Key level metadata [PASSED]
         
         Candidate Key level metadata [PASSED]
         Start validation of: 5.12 - Check constraint level metadata
         5.12 - Check constraint level metadata
         	M_5.12-1: [SKIPPED] - Database has no check constraint
         M_5.12-1: [SKIPPED]
         Check constraint level metadata [PASSED]
         
         Check constraint level metadata [PASSED]
         Start validation of: 5.13 - Trigger level metadata
         5.13 - Trigger level metadata
         	M_5.13-1: [SKIPPED] - Database has no triggers
         M_5.13-1: [SKIPPED]
         Trigger level metadata [PASSED]
         
         Trigger level metadata [PASSED]
         Start validation of: 5.14 - View level metadata
         5.14 - View level metadata
         	M_5.14-1: [SKIPPED] - Database has no view
         M_5.14-1: [SKIPPED]
         View level metadata [PASSED]
         
         View level metadata [PASSED]
         Start validation of: 5.15 - Routine level metadata
         5.15 - Routine level metadata
         	M_5.15-1: [SKIPPED] - Database has no routine
         M_5.15-1: [SKIPPED]
         Routine level metadata [PASSED]
         
         Routine level metadata [PASSED]
         Start validation of: 5.16 - Parameter level metadata
         5.16 - Parameter level metadata
         	M_5.16-1: [SKIPPED] - Database has no parameters
         M_5.16-1: [SKIPPED]
         Parameter level metadata [PASSED]
         
         Parameter level metadata [PASSED]
         Start validation of: 5.17 - User level metadata
         5.17 - User level metadata
         M_5.17-1-1: [OK]
         	M_5.17-1-1: [OK]
         A_M_5.17-1-1: [OK]
         	A_M_5.17-1-1: [OK]
         A_M_5.17-1-2: [OK]
         	A_M_5.17-1-2: [OK]
         User level metadata [PASSED]
         
         User level metadata [PASSED]
         Start validation of: 5.18 - Role level metadata
         5.18 - Role level metadata
         	M_5.18-1: [SKIPPED] - Database has no roles
         M_5.18-1: [SKIPPED]
         Role level metadata [PASSED]
         
         Role level metadata [PASSED]
         Start validation of: 5.19 - Privilege level metadata
         5.19 - Privilege level metadata
         	M_5.19-1: [SKIPPED] - Database has no privileges
         M_5.19-1: [SKIPPED]
         Privilege level metadata [PASSED]
         
         Privilege level metadata [PASSED]
         Start validation of: T_6.0 - Requirements for table data
         Requirements for table data T_6.0-2: [START] - Validating XML against XSD
         content/schema1/table1/table1.xml
         Requirements for table data T_6.0-2: [FINISH] - Validating XML against XSD
         T_6.0-2: [OK]
         	T_6.0-2: [OK]
         T_6.0 - Requirements for table data
         Requirements for table data T_6.0-1: [START] - Validating Primary Keys
         content/schema1/table1/table1.xml
         content/schema1/table1/table1.xml [OK]
         Requirements for table data T_6.0-1: [FINISH] - Validating Primary Keys
         Requirements for table data T_6.0-1: [START] - Validating Foreign Keys
         content/schema1/table1/table1.xml
         content/schema1/table1/table1.xml [OK]
         Requirements for table data T_6.0-1: [FINISH] - Validating Foreign Keys
         T_6.0-1: [OK]
         	T_6.0-1: [OK]
         Requirements for table data A_T_6.0-1-1: [START] - Validating foreign key null values
         Requirements for table data A_T_6.0-1-1: [FINISH] - Validating foreign key null values
         A_T_6.0-1-1: [OK]
         	A_T_6.0-1-1: [OK]
         Requirements for table data A_T_6.0-1-2: [START] - Validating data type
         content/schema1/table1/table1.xml
         	A_T_6.0-1-2: [ERROR] - Data type invalid - John is not in conformity with 'INTEGER' type in content/schema1/table1/table1.xml
         	A_T_6.0-1-2: [ERROR] - Data type invalid - Jane is not in conformity with 'INTEGER' type in content/schema1/table1/table1.xml
         content/schema1/table1/table1.xml [ERROR]
         Requirements for table data A_T_6.0-1-2: [FINISH] - Validating data type
         A_T_6.0-1-2: [ERROR]
         Requirements for table data [FAILED]
         	A_T_6.0-1-2: [ERROR]
         Requirements for table data [FAILED]
         
         Start validation of: T_6.1 - Table schema definition
         T_6.1 - Table schema definition
         T_6.1-1: [OK]
         	T_6.1-1: [OK]
         T_6.1-2: [OK]
         	T_6.1-2: [OK]
         T_6.1-3: [OK]
         	T_6.1-3: [OK]
         T_6.1-4: [OK]
         	T_6.1-4: [OK]
         Table schema definition [PASSED]
         Table schema definition [PASSED]
         
         Start validation of: T_6.3 - Date and timestamp data cells
         T_6.3 - Date and timestamp data cells
         T_6.3-1: [OK]
         	T_6.3-1: [OK]
         Date and timestamp data cells [PASSED]
         Date and timestamp data cells [PASSED]
         
         Start validation of: T_6.4 - Table data
         T_6.4 - Table data
         T_6.4-1: [OK]
         	T_6.4-1: [OK]
         Table data T_6.4-2: [START] - Validating row elements
         content/schema1/table1/table1.xml
         content/schema1/table1/table1.xml [OK]
         Table data T_6.4-2: [FINISH] - Validating row elements
         T_6.4-2: [OK]
         	T_6.4-2: [OK]
         T_6.4-4: [SKIPPED]
         	T_6.4-4: [SKIPPED] - Optional
         T_6.4-5: [OK]
         	T_6.4-5: [OK]
         Table data [PASSED]
         Table data [PASSED]
         
         Number of requirements passed [25]
         Number of sub-requirements ok [65]
         Number of requirements failed [2]
         Number of errors [4]
         Number of warnings [7]
         Number of requirements skipped [13]
         Validation process finished the SIARD is not valid.
         A report with a listing of information  about the individual validations could not be generated, please submit a bug report to help us fix this.
         Validate SIARD took 0m 1s to complete.
         Log files and migration reports were saved in /usr/share/java/dbptk-developer
         Troubleshooting information can be found at https://github.com/keeps/dbptk-developer/wiki/Troubleshooting
         Please report any problems at https://github.com/keeps/dbptk-developer/issues/new



----

.. _dpx-validator 1.0.2:

dpx-validator 1.0.2
-------------------


.. contents:: Files:
   :local:
   :depth: 1


.. _dpx-validator-1.0.2-file-scraper/f6c478bf-41c7-4e54-a85c-879b4c7edf66:

:ref:`file-scraper/f6c478bf-41c7-4e54-a85c-879b4c7edf66`
........................................................


**Validator output:**


.. code::


   InvalidField('Different file sizes from header (8432) and filesystem (8384)')
   MIME type (:unav) with version (:unav) is not supported.



----

.. _dpx-validator-1.0.2-corpus/file/507d9158-c62c-459e-9c7e-ad21899b89bb:

:ref:`corpus/file/507d9158-c62c-459e-9c7e-ad21899b89bb`
.......................................................


**Validator output:**


.. code::


   InvalidField('Encryption key in header not set to NULL or undefined')
   MIME type (:unav) with version (:unav) is not supported.



----

.. _dpx-validator-1.0.2-corpus/file/3dadcb0e-8424-4127-a9a9-69b4f3e868a8:

:ref:`corpus/file/3dadcb0e-8424-4127-a9a9-69b4f3e868a8`
.......................................................


**Validator output:**


.. code::


   InvalidField('Different file sizes from header (8432) and filesystem (8430)')
   MIME type (:unav) with version (:unav) is not supported.



----

.. _dpx-validator-1.0.2-corpus/file/4d39f111-3166-4602-a6f3-148471c2086b:

:ref:`corpus/file/4d39f111-3166-4602-a6f3-148471c2086b`
.......................................................


**Validator output:**


.. code::


   InvalidField('Offset to image (2097152) is more than file size (8432) ')
   InvalidField('Different file sizes from header (4028628992) and filesystem (8432)')
   MIME type (:unav) with version (:unav) is not supported.



----

.. _ExifTool 13.10:

ExifTool 13.10
--------------


.. contents:: Files:
   :local:
   :depth: 1


.. _ExifTool-13.10-corpus/file/6dcab94d-3470-4337-8818-56141811a190:

:ref:`corpus/file/6dcab94d-3470-4337-8818-56141811a190`
.......................................................


**Validator output:**


.. code::


   ExifVersion '022' is not 4 characters long



----

.. _ExifTool-13.10-corpus/file/da4ba779-78ea-4f45-9d79-8e1a44f4b197:

:ref:`corpus/file/da4ba779-78ea-4f45-9d79-8e1a44f4b197`
.......................................................


**Validator output:**


.. code::


   MIME type image/x-adobe-dng with version 1.7 is not supported.



----

.. _ffmpeg 6.0:

ffmpeg 6.0
----------


.. contents:: Files:
   :local:
   :depth: 1


.. _ffmpeg-6.0-file-scraper/c8d6dbdf-cd5c-4283-b897-d999608a7c6f:

:ref:`file-scraper/c8d6dbdf-cd5c-4283-b897-d999608a7c6f`
........................................................


**Validator output:**


.. code::


   [mxf @ 0x37d1480] local tag 0x3c0a with 0 size
   [jpeg2000 @ 0x37d7680] bpno became invalid
       Last message repeated 1007 times



----

.. _ffmpeg-6.0-file-scraper/690d68cf-7aeb-4257-bd66-ad62b218d1d8:

:ref:`file-scraper/690d68cf-7aeb-4257-bd66-ad62b218d1d8`
........................................................


**Validator output:**


.. code::


   [flac @ 0x3ada6c0] invalid sync code
   [flac @ 0x3ada6c0] invalid frame header
   [flac @ 0x3ada6c0] decode_frame() failed
   [flac @ 0x3ade400] invalid sync code
   [flac @ 0x3ade400] invalid frame header
   [flac @ 0x3ade400] decode_frame() failed
   Error while decoding stream #0:0: Invalid data found when processing input
   [flac @ 0x3ade400] invalid residual
   [flac @ 0x3ade400] decode_frame() failed
   Error while decoding stream #0:0: Invalid data found when processing input



----

.. _ffmpeg-6.0-corpus/file/703c3532-6341-421a-b4b2-a2a3ab7fab89:

:ref:`corpus/file/703c3532-6341-421a-b4b2-a2a3ab7fab89`
.......................................................


**Validator output:**


.. code::


   [mp3float @ 0x332c980] invalid new backstep -1



----

.. _ffmpeg-6.0-corpus/file/d832b0e8-15dc-4802-89f3-3590752866da:

:ref:`corpus/file/d832b0e8-15dc-4802-89f3-3590752866da`
.......................................................


**Validator output:**


.. code::


   [mp3float @ 0x280c840] Header missing
   Error while decoding stream #0:0: Invalid data found when processing input



----

.. _ffmpeg-6.0-corpus/file/9aef58b1-fb9a-4d2f-928d-ea4fcd1e26e8:

:ref:`corpus/file/9aef58b1-fb9a-4d2f-928d-ea4fcd1e26e8`
.......................................................


**Validator output:**


.. code::


   [mp3float @ 0x2824bc0] Header missing
   Error while decoding stream #0:0: Invalid data found when processing input



----

.. _ffmpeg-6.0-file-scraper/d3d095af-df79-4427-be70-3392a0b1e672:

:ref:`file-scraper/d3d095af-df79-4427-be70-3392a0b1e672`
........................................................


**Validator output:**


.. code::


   [pcm_s16be @ 0x368e4c0] Invalid PCM packet, data has size 3 but at least a size of 4 was expected
   Error while decoding stream #0:0: Invalid data found when processing input



----

.. _ffmpeg-6.0-corpus/file/1e21bb99-c686-4e5f-858f-f5a857a29c86:

:ref:`corpus/file/1e21bb99-c686-4e5f-858f-f5a857a29c86`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file with FFProbe.
   ffprobe version 6.0 Copyright (c) 2007-2023 the FFmpeg developers
     built with gcc 11 (GCC)
     configuration: 
     libavutil      58.  2.100 / 58.  2.100
     libavcodec     60.  3.100 / 60.  3.100
     libavformat    60.  3.100 / 60.  3.100
     libavdevice    60.  1.100 / 60.  1.100
     libavfilter     9.  3.100 /  9.  3.100
     libswscale      7.  1.100 /  7.  1.100
     libswresample   4. 10.100 /  4. 10.100
   [wav @ 0x22b3d00] no 'data' tag found
   /corpus/file-scraper/tests/data/audio_x-wav/invalid_2_bwf_RIFF_edited.wav: Invalid data found when processing input
   FFMpeg returned invalid return code: 1
   [wav @ 0x392b480] no 'data' tag found
   /corpus/file-scraper/tests/data/audio_x-wav/invalid_2_bwf_RIFF_edited.wav: Invalid data found when processing input
   [wav @ 0x392b480] no 'data' tag found
   /corpus/file-scraper/tests/data/audio_x-wav/invalid_2_bwf_RIFF_edited.wav: Invalid data found when processing input
   Extractor didn't produce any output streams.



----

.. _ffmpeg-6.0-corpus/file/5e601373-3d79-4d3c-bf18-621440677296:

:ref:`corpus/file/5e601373-3d79-4d3c-bf18-621440677296`
.......................................................


**Validator output:**


.. code::


   [pcm_u8 @ 0x2cf0b00] Invalid PCM packet, data has size 1 but at least a size of 2 was expected
   Error while decoding stream #0:0: Invalid data found when processing input



----

.. _ffmpeg-6.0-file-scraper/f37d1e1e-1161-4f70-9894-2cf40bc08119:

:ref:`file-scraper/f37d1e1e-1161-4f70-9894-2cf40bc08119`
........................................................


**Validator output:**


.. code::


   PCM A-law / G.711 A-law does not seem to be LPCM format.



----

.. _ffmpeg-6.0-corpus/file/7b474fe4-ceba-46c0-9605-583dd8b56783:

:ref:`corpus/file/7b474fe4-ceba-46c0-9605-583dd8b56783`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file with FFProbe.
   ffprobe version 6.0 Copyright (c) 2007-2023 the FFmpeg developers
     built with gcc 11 (GCC)
     configuration: 
     libavutil      58.  2.100 / 58.  2.100
     libavcodec     60.  3.100 / 60.  3.100
     libavformat    60.  3.100 / 60.  3.100
     libavdevice    60.  1.100 / 60.  1.100
     libavfilter     9.  3.100 /  9.  3.100
     libswscale      7.  1.100 /  7.  1.100
     libswresample   4. 10.100 /  4. 10.100
   [wav @ 0x3d6cd00] Invalid sample rate: -2013265748
   /corpus/file-scraper/tests/data/audio_x-wav/invalid__RIFF_edited.wav: Invalid data found when processing input
   FFMpeg returned invalid return code: 1
   [wav @ 0x2c9e480] Invalid sample rate: -2013265748
   /corpus/file-scraper/tests/data/audio_x-wav/invalid__RIFF_edited.wav: Invalid data found when processing input
   [wav @ 0x2c9e480] Invalid sample rate: -2013265748
   /corpus/file-scraper/tests/data/audio_x-wav/invalid__RIFF_edited.wav: Invalid data found when processing input
   Extractor didn't produce any output streams.



----

.. _ffmpeg-6.0-corpus/file/718c6593-6197-49f6-b2c3-6247e4b0e08d:

:ref:`corpus/file/718c6593-6197-49f6-b2c3-6247e4b0e08d`
.......................................................


**Validator output:**


.. code::


   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=72
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 9 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=88
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=88
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 4 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=74
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=69
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 19 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 8 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=75
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 6 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=75
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=75
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 4 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 7 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=95
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=95
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 1 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=88
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=73
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 13 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=71
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 24 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 27 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 25 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 2 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=89
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 3 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=68
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=68
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 6 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=69
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 3 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=73
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 12 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=80
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 9 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 2 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=72
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=74
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 5 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=73
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 4 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=72
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=72
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 8 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 1 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=68
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=68
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 43 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=93
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 7 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=70
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 12 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=67
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 2 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=68
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 2 times
   [dvvideo @ 0x29b45c0] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b45c0] Concealing bitstream errors
       Last message repeated 9 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=72
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 9 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=88
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=88
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 4 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=74
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=69
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 19 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 8 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=75
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 6 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=75
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=75
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 4 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 7 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=95
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=95
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 1 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=88
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=73
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 13 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=71
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 24 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 27 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 25 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 2 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=89
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 3 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=68
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=68
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 6 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=69
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 3 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=73
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 12 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=80
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 9 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 2 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=72
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=74
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 5 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=73
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 4 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=72
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=72
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 8 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 1 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=68
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=68
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 43 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=93
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 7 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=70
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 12 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=67
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 2 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=68
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 2 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 20 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 5 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 4 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=72
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 22 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=75
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 6 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=75
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=75
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 6 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 9 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 40 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=98
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 23 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 29 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 10 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=75
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 22 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=71
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 1 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=70
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 5 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=68
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 5 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=74
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 5 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=73
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 3 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=72
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=72
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 4 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 5 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 34 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=65
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 4 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=71
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=97
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 5 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=93
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 6 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=76
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=70
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 10 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=67
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 1 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=67
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 5 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=66
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 2 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=71
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=64
   [dvvideo @ 0x29b9d00] Concealing bitstream errors
       Last message repeated 4 times
   [dvvideo @ 0x29b9d00] AC EOB marker is absent pos=75
   [dvvideo @ 0x29b9d00] Concealing bitstream errors



----

.. _ffmpeg-6.0-corpus/file/5a9a84c1-c73f-4051-98c8-92772cc30863:

:ref:`corpus/file/5a9a84c1-c73f-4051-98c8-92772cc30863`
.......................................................


**Validator output:**


.. code::


   [mp3float @ 0x2dd7ec0] invalid new backstep -1



----

.. _ffmpeg-6.0-corpus/file/23e0ece3-63a9-41db-9c73-6bdfa4ce7adf:

:ref:`corpus/file/23e0ece3-63a9-41db-9c73-6bdfa4ce7adf`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file with FFProbe.
   ffprobe version 6.0 Copyright (c) 2007-2023 the FFmpeg developers
     built with gcc 11 (GCC)
     configuration: 
     libavutil      58.  2.100 / 58.  2.100
     libavcodec     60.  3.100 / 60.  3.100
     libavformat    60.  3.100 / 60.  3.100
     libavdevice    60.  1.100 / 60.  1.100
     libavfilter     9.  3.100 /  9.  3.100
     libswscale      7.  1.100 /  7.  1.100
     libswresample   4. 10.100 /  4. 10.100
   [mov,mp4,m4a,3gp,3g2,mj2 @ 0x1f8ed00] moov atom not found
   /corpus/file-scraper/tests/data/video_mp4/invalid__h264_aac_missing_data.mp4: Invalid data found when processing input
   FFMpeg returned invalid return code: 1
   [mov,mp4,m4a,3gp,3g2,mj2 @ 0x2f83480] moov atom not found
   /corpus/file-scraper/tests/data/video_mp4/invalid__h264_aac_missing_data.mp4: Invalid data found when processing input
   [mov,mp4,m4a,3gp,3g2,mj2 @ 0x2f83480] moov atom not found
   /corpus/file-scraper/tests/data/video_mp4/invalid__h264_aac_missing_data.mp4: Invalid data found when processing input
   Extractor didn't produce any output streams.



----

.. _ffmpeg-6.0-file-scraper/5fc90433-2a60-4b05-a565-caa392ea4b48:

:ref:`file-scraper/5fc90433-2a60-4b05-a565-caa392ea4b48`
........................................................


**Validator output:**


.. code::


   [hevc @ 0x3a1e700] offset_len 108 is invalid
   Error while decoding stream #0:0: Invalid data found when processing input
   [hevc @ 0x3a1e700] Could not find ref with POC 6
       Last message repeated 10 times



----

.. _ffmpeg-6.0-corpus/file/a4685bc5-ebe6-4a23-b97b-f6b482541e17:

:ref:`corpus/file/a4685bc5-ebe6-4a23-b97b-f6b482541e17`
.......................................................


**Validator output:**


.. code::


   [mpeg1video @ 0x2441880] Warning MVs not available



----

.. _ffmpeg-6.0-corpus/file/07d52e02-50d2-4c4d-ba9f-78adfda1efcf:

:ref:`corpus/file/07d52e02-50d2-4c4d-ba9f-78adfda1efcf`
.......................................................


**Validator output:**


.. code::


   [mpeg2video @ 0x31e0d40] Warning MVs not available



----

.. _ffmpeg-6.0-file-scraper/688c187d-6767-46bd-ad9d-bbef1df69d53:

:ref:`file-scraper/688c187d-6767-46bd-ad9d-bbef1df69d53`
........................................................


**Validator output:**


.. code::


   Truncating packet of size 55 to 40



----

.. _ffmpeg-6.0-file-scraper/ac3c1814-3216-4865-9f15-b840f7103b0a:

:ref:`file-scraper/ac3c1814-3216-4865-9f15-b840f7103b0a`
........................................................


**Validator output:**


.. code::


   [vc1 @ 0x29ce600] Bits overconsumption: 32677 > 32672 at 57x20
   [null @ 0x29cf380] Application provided invalid, non monotonically increasing dts to muxer in stream 0: 27 >= 27



----

.. _file-scraper 3.3.0:

file-scraper 3.3.0
------------------


.. contents:: Files:
   :local:
   :depth: 1


.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/b65b3be8-4a57-48ca-a1e2-8286a6d3b18e:

:ref:`corpus/file/b65b3be8-4a57-48ca-a1e2-8286a6d3b18e`
.......................................................


**Validator output:**


.. code::


   JsonExtractor produced an error: Extra data: line 28 column 1 (char 776)

JsonExtractor

----

.. _file-scraper-3.3.0-corpus/file/73063343-524a-43b4-b159-958e246a779e:

:ref:`corpus/file/73063343-524a-43b4-b159-958e246a779e`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/73063343-524a-43b4-b159-958e246a779e:

:ref:`corpus/file/73063343-524a-43b4-b159-958e246a779e`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/475d76f1-4fb0-478d-a61c-b9dc4b0b1e4e:

:ref:`file-scraper/475d76f1-4fb0-478d-a61c-b9dc4b0b1e4e`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/475d76f1-4fb0-478d-a61c-b9dc4b0b1e4e:

:ref:`file-scraper/475d76f1-4fb0-478d-a61c-b9dc4b0b1e4e`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/6bba2836-c52f-474e-851e-2b2c10090a02:

:ref:`file-scraper/6bba2836-c52f-474e-851e-2b2c10090a02`
........................................................


**Validator output:**


.. code::


   Given version 1.0 for the mimetype application/pdf is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/4c56c763-9ddc-4dfe-b332-081f001e1ba2:

:ref:`file-scraper/4c56c763-9ddc-4dfe-b332-081f001e1ba2`
........................................................


**Validator output:**


.. code::


   Given version 1.0 for the mimetype application/pdf is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/fd6c78df-033c-4219-95d9-bbae3e81923c:

:ref:`file-scraper/fd6c78df-033c-4219-95d9-bbae3e81923c`
........................................................


**Validator output:**


.. code::


   Given version 1.1 for the mimetype application/pdf is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/a0a4209a-239f-4cc7-9dd9-1f3f9b6bf624:

:ref:`file-scraper/a0a4209a-239f-4cc7-9dd9-1f3f9b6bf624`
........................................................


**Validator output:**


.. code::


   Given version 1.1 for the mimetype application/pdf is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/8380bd21-7ffb-4588-91f4-5eee469ee826:

:ref:`file-scraper/8380bd21-7ffb-4588-91f4-5eee469ee826`
........................................................


**Validator output:**


.. code::


   Given version 1.1 for the mimetype application/pdf is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/b22c925e-7e20-42f0-a2bb-04cdc0c10388:

:ref:`file-scraper/b22c925e-7e20-42f0-a2bb-04cdc0c10388`
........................................................


**Validator output:**


.. code::


   The stream has conflicting version 1.0, so it is omitted.

Scraper

----

.. _file-scraper-3.3.0-file-scraper/605fba04-371d-4de8-a1cc-a07bd4c80660:

:ref:`file-scraper/605fba04-371d-4de8-a1cc-a07bd4c80660`
........................................................


**Validator output:**


.. code::


   The stream has conflicting version 1.8, so it is omitted.

Scraper

----

.. _file-scraper-3.3.0-file-scraper/467e9ad2-a091-4af1-b364-fee4ce6fa320:

:ref:`file-scraper/467e9ad2-a091-4af1-b364-fee4ce6fa320`
........................................................


**Validator output:**


.. code::


   The stream has conflicting version 1.8, so it is omitted.

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/ce7338fd-ca45-4a3c-b2ce-bc26643bbb42:

:ref:`corpus/file/ce7338fd-ca45-4a3c-b2ce-bc26643bbb42`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/ce7338fd-ca45-4a3c-b2ce-bc26643bbb42:

:ref:`corpus/file/ce7338fd-ca45-4a3c-b2ce-bc26643bbb42`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/fa89ee6f-33a6-4c9b-80bf-726d4c6f647b:

:ref:`corpus/file/fa89ee6f-33a6-4c9b-80bf-726d4c6f647b`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/fa89ee6f-33a6-4c9b-80bf-726d4c6f647b:

:ref:`corpus/file/fa89ee6f-33a6-4c9b-80bf-726d4c6f647b`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/ca422367-f71a-46d0-8c76-1bd482a83c6c:

:ref:`file-scraper/ca422367-f71a-46d0-8c76-1bd482a83c6c`
........................................................


**Validator output:**


.. code::


   Given version (:unav) for the mimetype application/vnd.oasis.opendocument.formula is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/489a6094-91f4-4bc8-8f68-9b8c375560e2:

:ref:`corpus/file/489a6094-91f4-4bc8-8f68-9b8c375560e2`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/489a6094-91f4-4bc8-8f68-9b8c375560e2:

:ref:`corpus/file/489a6094-91f4-4bc8-8f68-9b8c375560e2`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/01b29796-ff3b-48d3-9413-7c3552545fe1:

:ref:`corpus/file/01b29796-ff3b-48d3-9413-7c3552545fe1`
.......................................................


**Validator output:**


.. code::


   Given version (:unav) for the mimetype application/vnd.oasis.opendocument.formula is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/560f4006-ef62-47a5-9862-9a390c435b6b:

:ref:`corpus/file/560f4006-ef62-47a5-9862-9a390c435b6b`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/560f4006-ef62-47a5-9862-9a390c435b6b:

:ref:`corpus/file/560f4006-ef62-47a5-9862-9a390c435b6b`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/a91f3402-337e-46cd-b542-9dc5eefc3fe2:

:ref:`corpus/file/a91f3402-337e-46cd-b542-9dc5eefc3fe2`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/a91f3402-337e-46cd-b542-9dc5eefc3fe2:

:ref:`corpus/file/a91f3402-337e-46cd-b542-9dc5eefc3fe2`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/70487cd5-d9d3-4934-aa54-3954b555c866:

:ref:`corpus/file/70487cd5-d9d3-4934-aa54-3954b555c866`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/70487cd5-d9d3-4934-aa54-3954b555c866:

:ref:`corpus/file/70487cd5-d9d3-4934-aa54-3954b555c866`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/703c816d-f54a-4d61-a42e-f7864f737ac3:

:ref:`corpus/file/703c816d-f54a-4d61-a42e-f7864f737ac3`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/703c816d-f54a-4d61-a42e-f7864f737ac3:

:ref:`corpus/file/703c816d-f54a-4d61-a42e-f7864f737ac3`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/acae6498-c72e-461c-a09c-631ee0e9d2f5:

:ref:`corpus/file/acae6498-c72e-461c-a09c-631ee0e9d2f5`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/acae6498-c72e-461c-a09c-631ee0e9d2f5:

:ref:`corpus/file/acae6498-c72e-461c-a09c-631ee0e9d2f5`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/847ff599-02b8-4b5e-acad-dbd19d6be508:

:ref:`corpus/file/847ff599-02b8-4b5e-acad-dbd19d6be508`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/847ff599-02b8-4b5e-acad-dbd19d6be508:

:ref:`corpus/file/847ff599-02b8-4b5e-acad-dbd19d6be508`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/85c450c4-4983-4143-9057-a1b1c30c08c4:

:ref:`corpus/file/85c450c4-4983-4143-9057-a1b1c30c08c4`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/85c450c4-4983-4143-9057-a1b1c30c08c4:

:ref:`corpus/file/85c450c4-4983-4143-9057-a1b1c30c08c4`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/23d70128-b0f7-443e-b628-a4417d04636d:

:ref:`file-scraper/23d70128-b0f7-443e-b628-a4417d04636d`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/zip with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/23d70128-b0f7-443e-b628-a4417d04636d:

:ref:`file-scraper/23d70128-b0f7-443e-b628-a4417d04636d`
........................................................


**Validator output:**


.. code::


   Given mimetype application/zip is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/7493c970-dcf6-4f79-9aa5-e50976798669:

:ref:`corpus/file/7493c970-dcf6-4f79-9aa5-e50976798669`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/7493c970-dcf6-4f79-9aa5-e50976798669:

:ref:`corpus/file/7493c970-dcf6-4f79-9aa5-e50976798669`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/de76b410-cbf9-42cc-9c15-f185c380eab6:

:ref:`corpus/file/de76b410-cbf9-42cc-9c15-f185c380eab6`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/de76b410-cbf9-42cc-9c15-f185c380eab6:

:ref:`corpus/file/de76b410-cbf9-42cc-9c15-f185c380eab6`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/6bc35440-424f-4ab6-ad16-b2eb3ee81255:

:ref:`corpus/file/6bc35440-424f-4ab6-ad16-b2eb3ee81255`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/6bc35440-424f-4ab6-ad16-b2eb3ee81255:

:ref:`corpus/file/6bc35440-424f-4ab6-ad16-b2eb3ee81255`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/ffc27390-4b2b-4431-8da5-5a751f8c0c4a:

:ref:`corpus/file/ffc27390-4b2b-4431-8da5-5a751f8c0c4a`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/ffc27390-4b2b-4431-8da5-5a751f8c0c4a:

:ref:`corpus/file/ffc27390-4b2b-4431-8da5-5a751f8c0c4a`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/842c1d4f-878a-404c-8dba-bce4f532ddb2:

:ref:`corpus/file/842c1d4f-878a-404c-8dba-bce4f532ddb2`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/842c1d4f-878a-404c-8dba-bce4f532ddb2:

:ref:`corpus/file/842c1d4f-878a-404c-8dba-bce4f532ddb2`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/1ddb16d1-52a5-4357-b157-97fa4dc06e34:

:ref:`file-scraper/1ddb16d1-52a5-4357-b157-97fa4dc06e34`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/vnd.rn-realmedia with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/1ddb16d1-52a5-4357-b157-97fa4dc06e34:

:ref:`file-scraper/1ddb16d1-52a5-4357-b157-97fa4dc06e34`
........................................................


**Validator output:**


.. code::


   Given mimetype application/vnd.rn-realmedia is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/088bb902-1fff-4e37-b1d7-6663986ef0d3:

:ref:`file-scraper/088bb902-1fff-4e37-b1d7-6663986ef0d3`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/vnd.rn-realmedia with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/088bb902-1fff-4e37-b1d7-6663986ef0d3:

:ref:`file-scraper/088bb902-1fff-4e37-b1d7-6663986ef0d3`
........................................................


**Validator output:**


.. code::


   Given mimetype application/vnd.rn-realmedia is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/afc6c651-7b4e-41ff-aba0-dd57ff0923f1:

:ref:`corpus/file/afc6c651-7b4e-41ff-aba0-dd57ff0923f1`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/warc with version -1.0 is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/afc6c651-7b4e-41ff-aba0-dd57ff0923f1:

:ref:`corpus/file/afc6c651-7b4e-41ff-aba0-dd57ff0923f1`
.......................................................


**Validator output:**


.. code::


   Given version -1.0 for the mimetype application/warc is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/dd51bf21-e022-4d9d-b91c-8de7da1fafc4:

:ref:`file-scraper/dd51bf21-e022-4d9d-b91c-8de7da1fafc4`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/x-siard with version 2.0 is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/6c9b7f2c-5cf3-4f61-9eaa-b8679107766e:

:ref:`file-scraper/6c9b7f2c-5cf3-4f61-9eaa-b8679107766e`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/zip with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/6c9b7f2c-5cf3-4f61-9eaa-b8679107766e:

:ref:`file-scraper/6c9b7f2c-5cf3-4f61-9eaa-b8679107766e`
........................................................


**Validator output:**


.. code::


   Given mimetype application/zip is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/d1f8698c-e599-45a9-9d5e-a3b952a632b9:

:ref:`file-scraper/d1f8698c-e599-45a9-9d5e-a3b952a632b9`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/d1f8698c-e599-45a9-9d5e-a3b952a632b9:

:ref:`file-scraper/d1f8698c-e599-45a9-9d5e-a3b952a632b9`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/d486aacb-afeb-4cdb-880c-2086d12381ab:

:ref:`corpus/file/d486aacb-afeb-4cdb-880c-2086d12381ab`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type audio/vnd.dolby.dd-raw with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/d486aacb-afeb-4cdb-880c-2086d12381ab:

:ref:`corpus/file/d486aacb-afeb-4cdb-880c-2086d12381ab`
.......................................................


**Validator output:**


.. code::


   Given mimetype audio/vnd.dolby.dd-raw is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/99b576cd-4ddb-45ba-b5d9-802fb9a88037:

:ref:`file-scraper/99b576cd-4ddb-45ba-b5d9-802fb9a88037`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/99b576cd-4ddb-45ba-b5d9-802fb9a88037:

:ref:`file-scraper/99b576cd-4ddb-45ba-b5d9-802fb9a88037`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/703c3532-6341-421a-b4b2-a2a3ab7fab89:

:ref:`corpus/file/703c3532-6341-421a-b4b2-a2a3ab7fab89`
.......................................................


**Validator output:**


.. code::


   Given version (:unav) for the mimetype audio/mpeg is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/406e5d9c-da24-479b-a38f-be6d9cb8603a:

:ref:`corpus/file/406e5d9c-da24-479b-a38f-be6d9cb8603a`
.......................................................


**Validator output:**


.. code::


   Given version (:unav) for the mimetype audio/x-wav is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/5e601373-3d79-4d3c-bf18-621440677296:

:ref:`corpus/file/5e601373-3d79-4d3c-bf18-621440677296`
.......................................................


**Validator output:**


.. code::


   Given version (:unav) for the mimetype audio/x-wav is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/7b474fe4-ceba-46c0-9605-583dd8b56783:

:ref:`corpus/file/7b474fe4-ceba-46c0-9605-583dd8b56783`
.......................................................


**Validator output:**


.. code::


   Given version (:unav) for the mimetype audio/x-wav is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/4cfb6860-53b5-430b-823a-18b5b8330968:

:ref:`corpus/file/4cfb6860-53b5-430b-823a-18b5b8330968`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type image/x-ms-bmp with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/4cfb6860-53b5-430b-823a-18b5b8330968:

:ref:`corpus/file/4cfb6860-53b5-430b-823a-18b5b8330968`
.......................................................


**Validator output:**


.. code::


   Given mimetype image/x-ms-bmp is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/8fbb8c2c-8c86-40ea-9343-cebe426e6309:

:ref:`corpus/file/8fbb8c2c-8c86-40ea-9343-cebe426e6309`
.......................................................


**Validator output:**


.. code::


   Given version GIF image data 10 x 6 for the mimetype image/gif is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/b2c7ca67-2919-46d7-8d3c-86926605ef80:

:ref:`corpus/file/b2c7ca67-2919-46d7-8d3c-86926605ef80`
.......................................................


**Validator output:**


.. code::


   Given version GIF image data 10 x 6 for the mimetype image/gif is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/0fd43dd2-f2ff-4077-ad58-ffbfa82fd779:

:ref:`corpus/file/0fd43dd2-f2ff-4077-ad58-ffbfa82fd779`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/0fd43dd2-f2ff-4077-ad58-ffbfa82fd779:

:ref:`corpus/file/0fd43dd2-f2ff-4077-ad58-ffbfa82fd779`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/f306998c-1942-47dd-a144-66d0b8c04967:

:ref:`corpus/file/f306998c-1942-47dd-a144-66d0b8c04967`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/f306998c-1942-47dd-a144-66d0b8c04967:

:ref:`corpus/file/f306998c-1942-47dd-a144-66d0b8c04967`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/45504c9c-26b0-428a-80a4-5fede1935f8c:

:ref:`corpus/file/45504c9c-26b0-428a-80a4-5fede1935f8c`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/45504c9c-26b0-428a-80a4-5fede1935f8c:

:ref:`corpus/file/45504c9c-26b0-428a-80a4-5fede1935f8c`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/8c545600-b8a8-4388-bbc4-8cc03081b96c:

:ref:`corpus/file/8c545600-b8a8-4388-bbc4-8cc03081b96c`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/8c545600-b8a8-4388-bbc4-8cc03081b96c:

:ref:`corpus/file/8c545600-b8a8-4388-bbc4-8cc03081b96c`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/93695f69-c07c-4699-ac87-3df0cf6b2453:

:ref:`file-scraper/93695f69-c07c-4699-ac87-3df0cf6b2453`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type image/vnd.microsoft.icon with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/93695f69-c07c-4699-ac87-3df0cf6b2453:

:ref:`file-scraper/93695f69-c07c-4699-ac87-3df0cf6b2453`
........................................................


**Validator output:**


.. code::


   Given mimetype image/vnd.microsoft.icon is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/d835f26b-36b4-46cc-a537-0403a9dce14c:

:ref:`file-scraper/d835f26b-36b4-46cc-a537-0403a9dce14c`
........................................................


**Validator output:**


.. code::


   CSV error on line 6: unexpected end of data
   MIME type (:unav) with version (:unav) is not supported.

CsvExtractor

----

.. _file-scraper-3.3.0-corpus/file/1c3acd6f-7783-4047-8473-33da34ec33ca:

:ref:`corpus/file/1c3acd6f-7783-4047-8473-33da34ec33ca`
.......................................................


**Validator output:**


.. code::


   Given version 3.2 for the mimetype text/html is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/65e97681-3a6c-4416-b4ff-b501a4f8a06b:

:ref:`file-scraper/65e97681-3a6c-4416-b4ff-b501a4f8a06b`
........................................................


**Validator output:**


.. code::


   Given version (:unav) for the mimetype text/html is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/fa318d1f-0d26-40a3-b35c-16b979943a72:

:ref:`file-scraper/fa318d1f-0d26-40a3-b35c-16b979943a72`
........................................................


**Validator output:**


.. code::


   Given version (:unav) for the mimetype text/html is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/0609ddb4-0588-45e2-b549-f561f2a56e97:

:ref:`file-scraper/0609ddb4-0588-45e2-b549-f561f2a56e97`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/0609ddb4-0588-45e2-b549-f561f2a56e97:

:ref:`file-scraper/0609ddb4-0588-45e2-b549-f561f2a56e97`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/cc704d60-34e6-48da-8722-ea7371d188e4:

:ref:`file-scraper/cc704d60-34e6-48da-8722-ea7371d188e4`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/cc704d60-34e6-48da-8722-ea7371d188e4:

:ref:`file-scraper/cc704d60-34e6-48da-8722-ea7371d188e4`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/23eef253-7589-4d14-ab9e-9a6bf1d4bde4:

:ref:`file-scraper/23eef253-7589-4d14-ab9e-9a6bf1d4bde4`
........................................................


**Validator output:**


.. code::


   Character decoding error: unknown encoding: UNKNOWN-8BIT

TextEncodingExtractor

----

.. _file-scraper-3.3.0-file-scraper/088de619-1a93-41e8-b138-26b291ffa7f7:

:ref:`file-scraper/088de619-1a93-41e8-b138-26b291ffa7f7`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/088de619-1a93-41e8-b138-26b291ffa7f7:

:ref:`file-scraper/088de619-1a93-41e8-b138-26b291ffa7f7`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/118ce794-2442-44db-b946-7485b6f67d4d:

:ref:`file-scraper/118ce794-2442-44db-b946-7485b6f67d4d`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/118ce794-2442-44db-b946-7485b6f67d4d:

:ref:`file-scraper/118ce794-2442-44db-b946-7485b6f67d4d`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/2e0d9fa9-632f-41a9-a33b-0cc8523005d5:

:ref:`file-scraper/2e0d9fa9-632f-41a9-a33b-0cc8523005d5`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/2e0d9fa9-632f-41a9-a33b-0cc8523005d5:

:ref:`file-scraper/2e0d9fa9-632f-41a9-a33b-0cc8523005d5`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/8550399d-f7d2-427e-a587-ed5754c2062b:

:ref:`file-scraper/8550399d-f7d2-427e-a587-ed5754c2062b`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/8550399d-f7d2-427e-a587-ed5754c2062b:

:ref:`file-scraper/8550399d-f7d2-427e-a587-ed5754c2062b`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/a0d79f72-8dc3-46b5-a329-12d68de5f10c:

:ref:`file-scraper/a0d79f72-8dc3-46b5-a329-12d68de5f10c`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/a0d79f72-8dc3-46b5-a329-12d68de5f10c:

:ref:`file-scraper/a0d79f72-8dc3-46b5-a329-12d68de5f10c`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/f9c567aa-36aa-419d-8c22-790e309d9b22:

:ref:`file-scraper/f9c567aa-36aa-419d-8c22-790e309d9b22`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/f9c567aa-36aa-419d-8c22-790e309d9b22:

:ref:`file-scraper/f9c567aa-36aa-419d-8c22-790e309d9b22`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/1b5b311e-7f13-4aa4-9e7c-855fe4487c48:

:ref:`file-scraper/1b5b311e-7f13-4aa4-9e7c-855fe4487c48`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/1b5b311e-7f13-4aa4-9e7c-855fe4487c48:

:ref:`file-scraper/1b5b311e-7f13-4aa4-9e7c-855fe4487c48`
........................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/45f588ed-07f9-40f8-b3bb-632ea2758897:

:ref:`corpus/file/45f588ed-07f9-40f8-b3bb-632ea2758897`
.......................................................


**Validator output:**


.. code::


   The Extractors produced conflicting values for charset: UNKNOWN-8BIT and US-ASCII

Scraper

----

.. _file-scraper-3.3.0-corpus/file/45f588ed-07f9-40f8-b3bb-632ea2758897:

:ref:`corpus/file/45f588ed-07f9-40f8-b3bb-632ea2758897`
.......................................................


**Validator output:**


.. code::


   Character decoding error: unknown encoding: UNKNOWN-8BIT

TextEncodingExtractor

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/5a9a84c1-c73f-4051-98c8-92772cc30863:

:ref:`corpus/file/5a9a84c1-c73f-4051-98c8-92772cc30863`
.......................................................


**Validator output:**


.. code::


   Given version (:unav) for the mimetype video/mp2t is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/612abb51-f6b3-40d7-8b22-f484d2668d57:

:ref:`corpus/file/612abb51-f6b3-40d7-8b22-f484d2668d57`
.......................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type application/octet-stream with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-corpus/file/612abb51-f6b3-40d7-8b22-f484d2668d57:

:ref:`corpus/file/612abb51-f6b3-40d7-8b22-f484d2668d57`
.......................................................


**Validator output:**


.. code::


   Given mimetype application/octet-stream is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Proper extractor was not found. The file was not analyzed.
   MIME type inode/x-empty with version (:unav) is not supported.

ExtractorNotFound

----

.. _file-scraper-3.3.0-file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863:

:ref:`file-scraper/e4d430d9-9f81-479c-b5d6-0069a1bf5863`
........................................................


**Validator output:**


.. code::


   Given mimetype inode/x-empty is not supported

Scraper

----

.. _file-scraper-3.3.0-corpus/file/da4ba779-78ea-4f45-9d79-8e1a44f4b197:

:ref:`corpus/file/da4ba779-78ea-4f45-9d79-8e1a44f4b197`
.......................................................


**Validator output:**


.. code::


   Given version 1.7 for the mimetype image/x-adobe-dng is not supported

Scraper

----

.. _Ghostscript 10.06.0:

Ghostscript 10.06.0
-------------------


.. contents:: Files:
   :local:
   :depth: 1


.. _Ghostscript-10.06.0-file-scraper/52f8f0df-bd86-45a2-8c82-fb57900ae739:

:ref:`file-scraper/52f8f0df-bd86-45a2-8c82-fb57900ae739`
........................................................


**Validator output:**


.. code::


   xref table was repaired
   error reading a stream
   Incorrect /Length for stream object



----

.. _Ghostscript-10.06.0-file-scraper/275c3a47-8798-4f26-bdbd-367a49ddef72:

:ref:`file-scraper/275c3a47-8798-4f26-bdbd-367a49ddef72`
........................................................


**Validator output:**


.. code::


   xref table was repaired
   xref entry not exactly 20 bytes
   xref entry not valid format



----

.. _Ghostscript-10.06.0-file-scraper/15cb88cf-248b-435b-bfde-125f09fcc9ef:

:ref:`file-scraper/15cb88cf-248b-435b-bfde-125f09fcc9ef`
........................................................


**Validator output:**


.. code::


   startxref offset invalid
   xref table was repaired
   error reading a stream
   Incorrect /Length for stream object



----

.. _Ghostscript-10.06.0-file-scraper/7a99b587-1f85-422c-b931-30ce39ab4955:

:ref:`file-scraper/7a99b587-1f85-422c-b931-30ce39ab4955`
........................................................


**Validator output:**


.. code::


   xref table was repaired
   xref entry not exactly 20 bytes
   xref entry not valid format



----

.. _Ghostscript-10.06.0-file-scraper/c4399821-916e-4db9-a036-07f9b1c9d98e:

:ref:`file-scraper/c4399821-916e-4db9-a036-07f9b1c9d98e`
........................................................


**Validator output:**


.. code::


   startxref offset invalid
   missing white space after number
   malformed number
   error executing PDF token
   xref table was repaired
   A closing mark (] or >>) had no matching mark, ignoring the closing mark
   Incorrect /Length for stream object
   encountered more q than Q
   garbage left on stack
   Possible missing white space between operators



----

.. _Ghostscript-10.06.0-file-scraper/a396fcb4-c412-41f7-9ae5-f7519f66448a:

:ref:`file-scraper/a396fcb4-c412-41f7-9ae5-f7519f66448a`
........................................................


**Validator output:**


.. code::


   xref table was repaired
   xref entry not exactly 20 bytes
   xref entry not valid format



----

.. _Ghostscript-10.06.0-file-scraper/42f24218-11c8-4a6f-bab2-fa58cc015d58:

:ref:`file-scraper/42f24218-11c8-4a6f-bab2-fa58cc015d58`
........................................................


**Validator output:**


.. code::


   startxref offset invalid
   xref table was repaired



----

.. _Ghostscript-10.06.0-file-scraper/b4acb5d5-8b8e-4b4a-9cdf-7bd099f25a01:

:ref:`file-scraper/b4acb5d5-8b8e-4b4a-9cdf-7bd099f25a01`
........................................................


**Validator output:**


.. code::


   xref table was repaired
   xref entry not exactly 20 bytes
   xref entry not valid format



----

.. _Ghostscript-10.06.0-file-scraper/9bec28c0-42f9-4556-ab46-f3457df5540a:

:ref:`file-scraper/9bec28c0-42f9-4556-ab46-f3457df5540a`
........................................................


**Validator output:**


.. code::


   startxref offset invalid
   missing white space after number
   malformed number
   error executing PDF token
   xref table was repaired
   A closing mark (] or >>) had no matching mark, ignoring the closing mark
   Incorrect /Length for stream object
   encountered more q than Q
   garbage left on stack
   Possible missing white space between operators



----

.. _Ghostscript-10.06.0-file-scraper/1d0ea0f9-7029-405b-9d7e-eca47adfcd7a:

:ref:`file-scraper/1d0ea0f9-7029-405b-9d7e-eca47adfcd7a`
........................................................


**Validator output:**


.. code::


   xref table was repaired
   xref entry not exactly 20 bytes
   xref entry not valid format



----

.. _Ghostscript-10.06.0-file-scraper/50dd48e8-de3b-4e46-aa8e-2ec6f698c56e:

:ref:`file-scraper/50dd48e8-de3b-4e46-aa8e-2ec6f698c56e`
........................................................


**Validator output:**


.. code::


   error executing PDF token
   Couldn't find a named resource



----

.. _Ghostscript-10.06.0-file-scraper/fd536f85-6f7d-4cbb-aa65-a7d251d77cb2:

:ref:`file-scraper/fd536f85-6f7d-4cbb-aa65-a7d251d77cb2`
........................................................


**Validator output:**


.. code::


   startxref offset invalid
   error executing PDF token
   xref table was repaired
   Couldn't find a named resource



----

.. _Ghostscript-10.06.0-file-scraper/3744d871-0720-4089-b871-4d264c692bd3:

:ref:`file-scraper/3744d871-0720-4089-b871-4d264c692bd3`
........................................................


**Validator output:**


.. code::


   xref table was repaired
   xref entry not exactly 20 bytes
   xref entry not valid format



----

.. _Ghostscript-10.06.0-file-scraper/114f7207-5dc9-491b-a978-2394e6b8cc92:

:ref:`file-scraper/114f7207-5dc9-491b-a978-2394e6b8cc92`
........................................................


**Validator output:**


.. code::


   xref table was repaired
   error reading a stream
   Incorrect /Length for stream object



----

.. _Ghostscript-10.06.0-file-scraper/cc51790d-b251-4e1a-ac86-3980981d3ee6:

:ref:`file-scraper/cc51790d-b251-4e1a-ac86-3980981d3ee6`
........................................................


**Validator output:**


.. code::


   xref table was repaired
   xref entry not exactly 20 bytes
   xref entry not valid format



----

.. _Ghostscript-10.06.0-file-scraper/49a97c44-37c5-4855-b10f-7f1c031a2eff:

:ref:`file-scraper/49a97c44-37c5-4855-b10f-7f1c031a2eff`
........................................................


**Validator output:**


.. code::


   error executing PDF token
   Couldn't find a named resource



----

.. _Ghostscript-10.06.0-file-scraper/a4992834-6697-48b5-a104-e70c7dee22eb:

:ref:`file-scraper/a4992834-6697-48b5-a104-e70c7dee22eb`
........................................................


**Validator output:**


.. code::


   startxref offset invalid
   xref table was repaired



----

.. _Ghostscript-10.06.0-file-scraper/0de7ba37-03da-4f5b-9928-404bdececd42:

:ref:`file-scraper/0de7ba37-03da-4f5b-9928-404bdececd42`
........................................................


**Validator output:**


.. code::


   xref table was repaired
   xref entry not exactly 20 bytes
   xref entry not valid format



----

.. _Ghostscript-10.06.0-file-scraper/07f8f586-1d9d-4f8e-8486-c4cb94dca022:

:ref:`file-scraper/07f8f586-1d9d-4f8e-8486-c4cb94dca022`
........................................................


**Validator output:**


.. code::


   error executing PDF token
   Couldn't find a named resource



----

.. _Ghostscript-10.06.0-file-scraper/87af55ef-9b6e-4f05-8c04-3e146c310efe:

:ref:`file-scraper/87af55ef-9b6e-4f05-8c04-3e146c310efe`
........................................................


**Validator output:**


.. code::


   Can't repair xref, repair already performed
   xref table was repaired
   error reading a stream
   A closing mark (] or >>) had no matching mark, ignoring the closing mark



----

.. _Ghostscript-10.06.0-file-scraper/f1856ee2-1690-43f1-8902-516dd6ba077e:

:ref:`file-scraper/f1856ee2-1690-43f1-8902-516dd6ba077e`
........................................................


**Validator output:**


.. code::


   xref table was repaired
   xref entry not exactly 20 bytes
   xref entry not valid format



----

.. _ImageMagick 6.9.13-61:

ImageMagick 6.9.13-61
---------------------


.. contents:: Files:
   :local:
   :depth: 1


.. _ImageMagick-6.9.13-61-corpus/file/8fbb8c2c-8c86-40ea-9343-cebe426e6309:

:ref:`corpus/file/8fbb8c2c-8c86-40ea-9343-cebe426e6309`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file
   improper image header `/corpus/file-scraper/tests/data/image_gif/invalid_1987a_broken_header.gif' @ error/gif.c/ReadGIFImage/1046
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-corpus/file/79f4b2b7-9eac-4352-a188-91c1e50ceeab:

:ref:`corpus/file/79f4b2b7-9eac-4352-a188-91c1e50ceeab`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file
   corrupt image `/corpus/file-scraper/tests/data/image_gif/invalid_1987a_truncated.gif' @ error/gif.c/DecodeImage/426
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-corpus/file/b2c7ca67-2919-46d7-8d3c-86926605ef80:

:ref:`corpus/file/b2c7ca67-2919-46d7-8d3c-86926605ef80`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file
   improper image header `/corpus/file-scraper/tests/data/image_gif/invalid_1989a_broken_header.gif' @ error/gif.c/ReadGIFImage/1046
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-corpus/file/866f401f-f48d-4c94-802c-39a56bfa6017:

:ref:`corpus/file/866f401f-f48d-4c94-802c-39a56bfa6017`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file
   negative or zero image size `/corpus/file-scraper/tests/data/image_gif/invalid_1989a_truncated.gif' @ error/gif.c/ReadGIFImage/1422
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-corpus/file/8c8159e9-97ac-48ae-a649-523425165481:

:ref:`corpus/file/8c8159e9-97ac-48ae-a649-523425165481`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file
   Malformed JP2 file format: second box must be file type box
    `OpenJP2' @ error/jp2.c/JP2ErrorHandler/197
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-file-scraper/1d48d922-47b3-4edf-a383-b0d86c3ebd84:

:ref:`file-scraper/1d48d922-47b3-4edf-a383-b0d86c3ebd84`
........................................................


**Validator output:**


.. code::


   Error in analyzing file
   Stream error while reading JP2 Header box: box length is inconsistent.
    `OpenJP2' @ error/jp2.c/JP2ErrorHandler/197
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-file-scraper/09c3deaa-0d7d-48b2-b651-422995356f6b:

:ref:`file-scraper/09c3deaa-0d7d-48b2-b651-422995356f6b`
........................................................


**Validator output:**


.. code::


   Error in analyzing file
   Bogus marker length `/corpus/file-scraper/tests/data/image_jpeg/invalid_1.01_data_changed.jpg' @ error/jpeg.c/JPEGErrorHandler/360
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-corpus/file/aad28cd5-cfb7-4cba-bf0c-354a95811f71:

:ref:`corpus/file/aad28cd5-cfb7-4cba-bf0c-354a95811f71`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file
   Read Exception `/corpus/file-scraper/tests/data/image_png/invalid_1.2_no_IEND.png' @ error/png.c/MagickPNGErrorHandler/1646
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-corpus/file/4a0b1b9a-6d4b-466a-982d-412f32c5c049:

:ref:`corpus/file/4a0b1b9a-6d4b-466a-982d-412f32c5c049`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file
   IHDR: CRC error `/corpus/file-scraper/tests/data/image_png/invalid_1.2_no_IHDR.png' @ error/png.c/MagickPNGErrorHandler/1646
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-file-scraper/6e0e263e-b413-4f0b-a304-ed1b69324c82:

:ref:`file-scraper/6e0e263e-b413-4f0b-a304-ed1b69324c82`
........................................................


**Validator output:**


.. code::


   Error in analyzing file
   IHDR: CRC error `/corpus/file-scraper/tests/data/image_png/invalid_1.2_wrong_CRC.png' @ error/png.c/MagickPNGErrorHandler/1646
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-corpus/file/a86e7a9e-e099-489a-b399-3eb1a500d7c9:

:ref:`corpus/file/a86e7a9e-e099-489a-b399-3eb1a500d7c9`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file
   Too large strip byte count 3355443231, strip 0. Limiting to 85456. `TIFFFillStrip' @ error/tiff.c/TIFFErrors/509
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-corpus/file/95040a99-efbf-4e85-989e-e54f46e304f8:

:ref:`corpus/file/95040a99-efbf-4e85-989e-e54f46e304f8`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file
   Sanity check on directory count failed, zero tag directories not supported. `TIFFFetchDirectory' @ error/tiff.c/TIFFErrors/509
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-file-scraper/6f442eac-99b3-4d19-946f-d91c6472129f:

:ref:`file-scraper/6f442eac-99b3-4d19-946f-d91c6472129f`
........................................................


**Validator output:**


.. code::


   Error in analyzing file
   corrupt image `/corpus/file-scraper/tests/data/image_webp/invalid__lossless_with_lossy_header.webp' @ error/webp.c/ReadWEBPImage/652
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-file-scraper/8e5c274c-f866-47e4-8d94-7f2b9ec9368b:

:ref:`file-scraper/8e5c274c-f866-47e4-8d94-7f2b9ec9368b`
........................................................


**Validator output:**


.. code::


   Error in analyzing file
   insufficient image data in file `/corpus/file-scraper/tests/data/image_webp/invalid__missing_bitstream.webp' @ error/webp.c/ReadWEBPImage/601
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-file-scraper/ef8f4899-2396-4b46-adfc-bc96f84d2cdd:

:ref:`file-scraper/ef8f4899-2396-4b46-adfc-bc96f84d2cdd`
........................................................


**Validator output:**


.. code::


   Error in analyzing file
   insufficient image data in file `/corpus/file-scraper/tests/data/image_webp/invalid__missing_icc_profile.webp' @ error/webp.c/ReadWEBPImage/601
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-file-scraper/f7583972-f036-43a3-ab4a-a1583c41b0ea:

:ref:`file-scraper/f7583972-f036-43a3-ab4a-a1583c41b0ea`
........................................................


**Validator output:**


.. code::


   Error in analyzing file
   insufficient image data in file `/corpus/file-scraper/tests/data/image_webp/invalid__missing_image_data.webp' @ error/webp.c/ReadWEBPImage/601
   Extractor didn't produce any output streams.



----

.. _ImageMagick-6.9.13-61-corpus/file/64ffd610-755a-4b5b-8896-d152257dd24e:

:ref:`corpus/file/64ffd610-755a-4b5b-8896-d152257dd24e`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file
   Input/output error `/corpus/file-scraper/tests/data/image_x-adobe-dng/invalid_1.4_edited_header.dng' @ error/dng.c/ReadDNGImage/503
   Extractor didn't produce any output streams.



----

.. _JHOVE 1.32.1:

JHOVE 1.32.1
------------


.. contents:: Files:
   :local:
   :depth: 1


.. _JHOVE-1.32.1-file-scraper/2281790a-4bbd-49d6-9584-61ed31010ea7:

:ref:`file-scraper/2281790a-4bbd-49d6-9584-61ed31010ea7`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:44:20+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_epub+zip/invalid_2.0.1_libreoffice.epub">
     <reportingModule release="1.3" date="2023-06-12">EPUB-ptc</reportingModule>
     <size>1899</size>
     <format>EPUB</format>
     <version>2.0.1</version>
     <status>Well-Formed, but not valid</status>
     <messages>
      <message severity="error" id="RSC-005" infoLink="https://github.com/openpreserve/jhove/wiki/EPUB-ptc-Messages#rsc-005">RSC-005, ERROR, [Error while parsing file: element "title" not allowed here; expected the element end-tag or element "base", "link", "meta", "script" or "style"], OEBPS/sections/section0001.xhtml (2-109)</message>
      <message severity="error" id="RSC-005" infoLink="https://github.com/openpreserve/jhove/wiki/EPUB-ptc-Messages#rsc-005">RSC-005, ERROR, [Error while parsing file: element "title" not allowed here; expected the element end-tag or element "base", "link", "meta", "script" or "style"], OEBPS/sections/section0001.xhtml (2-66)</message>
     </messages>
     <mimeType>application/epub+zip</mimeType>
     <properties>
      <property>
       <name>EPUBMetadata</name>
       <values arity="List" type="Property">
       <property>
        <name>CharacterCount</name>
        <values arity="Scalar" type="Long">
         <value>71</value>
        </values>
       </property>
       <property>
        <name>Language</name>
        <values arity="Scalar" type="String">
         <value>en</value>
        </values>
       </property>
       <property>
        <name>Info</name>
        <values arity="Set" type="Property">
        <property>
         <name>Creator</name>
         <values arity="Scalar" type="String">
          <value>CSC</value>
         </values>
        </property>
        <property>
         <name>Identifier</name>
         <values arity="Scalar" type="String">
          <value>f6a564df-df42-4768-a7e5-3d8178be9433</value>
         </values>
        </property>
        <property>
         <name>Title</name>
         <values arity="Scalar" type="String">
          <value>Testitiedosto</value>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>Resources</name>
        <values arity="Array" type="String">
         <value>OEBPS/sections/section0001.xhtml</value>
         <value>OEBPS/styles/stylesheet.css</value>
        </values>
       </property>
       <property>
        <name>MediaTypes</name>
        <values arity="Array" type="String">
         <value>application/x-dtbncx+xml</value>
         <value>application/xhtml+xml</value>
         <value>text/css</value>
        </values>
       </property>
       </values>
      </property>
     </properties>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/cc3ebd39-d7b0-498d-8398-86bbb6b971e7:

:ref:`file-scraper/cc3ebd39-d7b0-498d-8398-86bbb6b971e7`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:44:27+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_epub+zip/invalid_3_libreoffice.epub">
     <reportingModule release="1.3" date="2023-06-12">EPUB-ptc</reportingModule>
     <lastModified>0002-11-30T00:00:00+02:00</lastModified>
     <size>2334</size>
     <format>EPUB</format>
     <version>3.3</version>
     <status>Well-Formed, but not valid</status>
     <messages>
      <message severity="error" id="RSC-017" infoLink="https://github.com/openpreserve/jhove/wiki/EPUB-ptc-Messages#rsc-017">RSC-017, WARN, [Warning while parsing file: The "head" element should have a "title" child element.], OEBPS/toc.xhtml (2-93)</message>
      <message severity="error" id="CSS-001" infoLink="https://github.com/openpreserve/jhove/wiki/EPUB-ptc-Messages#css-001">CSS-001, ERROR, [The "direction" property must not be included in an EPUB Style Sheet.], OEBPS/styles/stylesheet.css (11-3)</message>
      <message severity="error" id="RSC-017" infoLink="https://github.com/openpreserve/jhove/wiki/EPUB-ptc-Messages#rsc-017">RSC-017, WARN, [Warning while parsing file: The "head" element should have a "title" child element.], OEBPS/sections/section0001.xhtml (2-50)</message>
     </messages>
     <mimeType>application/epub+zip</mimeType>
     <properties>
      <property>
       <name>EPUBMetadata</name>
       <values arity="List" type="Property">
       <property>
        <name>CharacterCount</name>
        <values arity="Scalar" type="Long">
         <value>80</value>
        </values>
       </property>
       <property>
        <name>Language</name>
        <values arity="Scalar" type="String">
         <value>en</value>
        </values>
       </property>
       <property>
        <name>Info</name>
        <values arity="Set" type="Property">
        <property>
         <name>Creator</name>
         <values arity="Scalar" type="String">
          <value>CSC</value>
         </values>
        </property>
        <property>
         <name>Identifier</name>
         <values arity="Scalar" type="String">
          <value>033c219e-f55b-4d8e-b57d-1dab71e198a8</value>
         </values>
        </property>
        <property>
         <name>Title</name>
         <values arity="Scalar" type="String">
          <value>Testitiedosto</value>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>Resources</name>
        <values arity="Array" type="String">
         <value>OEBPS/sections/section0001.xhtml</value>
         <value>OEBPS/styles/stylesheet.css</value>
        </values>
       </property>
       <property>
        <name>MediaTypes</name>
        <values arity="Array" type="String">
         <value>application/x-dtbncx+xml</value>
         <value>application/xhtml+xml</value>
         <value>text/css</value>
        </values>
       </property>
       </values>
      </property>
     </properties>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/1759ce1d-b7d7-47a2-90bf-a31b4032ea6a:

:ref:`file-scraper/1759ce1d-b7d7-47a2-90bf-a31b4032ea6a`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:44:35+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_epub+zip/invalid_3_mimetype_not_first.epub">
     <reportingModule release="1.3" date="2023-06-12">EPUB-ptc</reportingModule>
     <lastModified>2022-03-25T13:44:14+02:00</lastModified>
     <size>6604</size>
     <format>EPUB</format>
     <version>3.3</version>
     <status>Not well-formed</status>
     <messages>
      <message severity="error" id="PKG-006" infoLink="https://github.com/openpreserve/jhove/wiki/EPUB-ptc-Messages#pkg-006">PKG-006, ERROR, [Mimetype file entry is missing or is not the first file in the archive.], /tmp/epub13854011366015568993.epub</message>
     </messages>
     <mimeType>application/epub+zip</mimeType>
     <properties>
      <property>
       <name>EPUBMetadata</name>
       <values arity="List" type="Property">
       <property>
        <name>CharacterCount</name>
        <values arity="Scalar" type="Long">
         <value>126</value>
        </values>
       </property>
       <property>
        <name>Language</name>
        <values arity="Scalar" type="String">
         <value>en</value>
        </values>
       </property>
       <property>
        <name>Info</name>
        <values arity="Set" type="Property">
        <property>
         <name>Contributor</name>
         <values arity="Scalar" type="String">
          <value>Pages Publishing macOS v1.0</value>
         </values>
        </property>
        <property>
         <name>Creator</name>
         <values arity="Scalar" type="String">
          <value>CSC</value>
         </values>
        </property>
        <property>
         <name>Date</name>
         <values arity="Scalar" type="String">
          <value>2022-03-25</value>
         </values>
        </property>
        <property>
         <name>Identifier</name>
         <values arity="Scalar" type="String">
          <value>875F8FB6-C6CE-43B4-BF46-FF15658F20C3</value>
         </values>
        </property>
        <property>
         <name>Title</name>
         <values arity="Scalar" type="String">
          <value>Testitiedosto</value>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>Resources</name>
        <values arity="Array" type="String">
         <value>OPS/chapter-1.xhtml</value>
         <value>OPS/css/book.css</value>
         <value>OPS/images/cover-image.png</value>
         <value>OPS/js/book.js</value>
         <value>OPS/toc.xhtml</value>
        </values>
       </property>
       <property>
        <name>MediaTypes</name>
        <values arity="Array" type="String">
         <value>application/x-dtbncx+xml</value>
         <value>application/xhtml+xml</value>
         <value>image/png</value>
         <value>text/css</value>
         <value>text/javascript</value>
        </values>
       </property>
       <property>
        <name>hasScripts</name>
        <values arity="Scalar" type="Boolean">
         <value>true</value>
        </values>
       </property>
       </values>
      </property>
     </properties>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/52f8f0df-bd86-45a2-8c82-fb57900ae739:

:ref:`file-scraper/52f8f0df-bd86-45a2-8c82-fb57900ae739`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:26+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.2_payload_altered.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>11589</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="0" severity="error" id="PDF-HUL-85" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-85">No document catalog dictionary</message>
      <message offset="11215" severity="error" id="PDF-HUL-37" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-37">Invalid object definition</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/275c3a47-8798-4f26-bdbd-367a49ddef72:

:ref:`file-scraper/275c3a47-8798-4f26-bdbd-367a49ddef72`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:28+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.2_removed_xref.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>11573</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="11549" severity="error" id="PDF-HUL-33" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-33">Improperly nested dictionary delimiters</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/15cb88cf-248b-435b-bfde-125f09fcc9ef:

:ref:`file-scraper/15cb88cf-248b-435b-bfde-125f09fcc9ef`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:30+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.3_payload_altered.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>9520</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="0" severity="error" id="PDF-HUL-86" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-86">No document catalog dictionary</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>
   edu.harvard.hul.ois.jhove.module.pdf.PdfInvalidException: Invalid object definition
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.getNext(Parser.java:129)
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.readObjectDef(Parser.java:216)
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.readObjectDef(Parser.java:200)
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.readObjectDef(Parser.java:475)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.getObject(PdfModule.java:2796)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.resolveIndirectObject(PdfModule.java:2766)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.readDocCatalogDict(PdfModule.java:1603)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.parse(PdfModule.java:844)
   	at edu.harvard.hul.ois.jhove.JhoveBase.processFile(JhoveBase.java:831)
   	at edu.harvard.hul.ois.jhove.JhoveBase.process(JhoveBase.java:603)
   	at edu.harvard.hul.ois.jhove.JhoveBase.dispatch(JhoveBase.java:479)
   	at edu.harvard.hul.ois.jhove.Jhove.main(Jhove.java:265)



----

.. _JHOVE-1.32.1-file-scraper/7a99b587-1f85-422c-b931-30ce39ab4955:

:ref:`file-scraper/7a99b587-1f85-422c-b931-30ce39ab4955`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:31+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.3_removed_xref.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>9501</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="9478" severity="error" id="PDF-HUL-33" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-33">Improperly nested dictionary delimiters</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/c4399821-916e-4db9-a036-07f9b1c9d98e:

:ref:`file-scraper/c4399821-916e-4db9-a036-07f9b1c9d98e`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:33+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.4_payload_altered.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>10987</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="0" severity="error" id="PDF-HUL-86" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-86">No document catalog dictionary</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>
   edu.harvard.hul.ois.jhove.module.pdf.PdfInvalidException: Invalid object definition
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.getNext(Parser.java:129)
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.readObjectDef(Parser.java:216)
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.readObjectDef(Parser.java:200)
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.readObjectDef(Parser.java:475)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.getObject(PdfModule.java:2796)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.resolveIndirectObject(PdfModule.java:2766)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.readDocCatalogDict(PdfModule.java:1603)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.parse(PdfModule.java:844)
   	at edu.harvard.hul.ois.jhove.JhoveBase.processFile(JhoveBase.java:831)
   	at edu.harvard.hul.ois.jhove.JhoveBase.process(JhoveBase.java:603)
   	at edu.harvard.hul.ois.jhove.JhoveBase.dispatch(JhoveBase.java:479)
   	at edu.harvard.hul.ois.jhove.Jhove.main(Jhove.java:265)



----

.. _JHOVE-1.32.1-file-scraper/a396fcb4-c412-41f7-9ae5-f7519f66448a:

:ref:`file-scraper/a396fcb4-c412-41f7-9ae5-f7519f66448a`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:34+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.4_removed_xref.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>10968</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="10944" severity="error" id="PDF-HUL-33" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-33">Improperly nested dictionary delimiters</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/42f24218-11c8-4a6f-bab2-fa58cc015d58:

:ref:`file-scraper/42f24218-11c8-4a6f-bab2-fa58cc015d58`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:37+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.5_payload_altered.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>9590</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="0" severity="error" id="PDF-HUL-140" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-140">Document catalog dictionary object number and trailer root ref number are inconsistent.</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/b4acb5d5-8b8e-4b4a-9cdf-7bd099f25a01:

:ref:`file-scraper/b4acb5d5-8b8e-4b4a-9cdf-7bd099f25a01`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:39+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.5_removed_xref.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>9571</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="9548" severity="error" id="PDF-HUL-33" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-33">Improperly nested dictionary delimiters</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/9bec28c0-42f9-4556-ab46-f3457df5540a:

:ref:`file-scraper/9bec28c0-42f9-4556-ab46-f3457df5540a`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:40+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.6_payload_altered.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>10987</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="0" severity="error" id="PDF-HUL-86" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-86">No document catalog dictionary</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>
   edu.harvard.hul.ois.jhove.module.pdf.PdfInvalidException: Invalid object definition
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.getNext(Parser.java:129)
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.readObjectDef(Parser.java:216)
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.readObjectDef(Parser.java:200)
   	at edu.harvard.hul.ois.jhove.module.pdf.Parser.readObjectDef(Parser.java:475)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.getObject(PdfModule.java:2796)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.resolveIndirectObject(PdfModule.java:2766)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.readDocCatalogDict(PdfModule.java:1603)
   	at edu.harvard.hul.ois.jhove.module.PdfModule.parse(PdfModule.java:844)
   	at edu.harvard.hul.ois.jhove.JhoveBase.processFile(JhoveBase.java:831)
   	at edu.harvard.hul.ois.jhove.JhoveBase.process(JhoveBase.java:603)
   	at edu.harvard.hul.ois.jhove.JhoveBase.dispatch(JhoveBase.java:479)
   	at edu.harvard.hul.ois.jhove.Jhove.main(Jhove.java:265)



----

.. _JHOVE-1.32.1-file-scraper/1d0ea0f9-7029-405b-9d7e-eca47adfcd7a:

:ref:`file-scraper/1d0ea0f9-7029-405b-9d7e-eca47adfcd7a`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:42+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.6_removed_xref.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>10968</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="10944" severity="error" id="PDF-HUL-33" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-33">Improperly nested dictionary delimiters</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/fd536f85-6f7d-4cbb-aa65-a7d251d77cb2:

:ref:`file-scraper/fd536f85-6f7d-4cbb-aa65-a7d251d77cb2`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:45+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.7_payload_altered.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>10921</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="0" severity="error" id="PDF-HUL-86" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-86">No document catalog dictionary</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/3744d871-0720-4089-b871-4d264c692bd3:

:ref:`file-scraper/3744d871-0720-4089-b871-4d264c692bd3`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:47+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_1.7_removed_xref.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>10968</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="10944" severity="error" id="PDF-HUL-33" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-33">Improperly nested dictionary delimiters</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/114f7207-5dc9-491b-a978-2394e6b8cc92:

:ref:`file-scraper/114f7207-5dc9-491b-a978-2394e6b8cc92`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:48+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_A-1a_payload_altered.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>23072</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="0" severity="error" id="PDF-HUL-85" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-85">No document catalog dictionary</message>
      <message offset="22168" severity="error" id="PDF-HUL-37" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-37">Invalid object definition</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/cc51790d-b251-4e1a-ac86-3980981d3ee6:

:ref:`file-scraper/cc51790d-b251-4e1a-ac86-3980981d3ee6`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:45:54+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_A-1a_removed_xref.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>23056</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="23032" severity="error" id="PDF-HUL-33" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-33">Improperly nested dictionary delimiters</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/b22c925e-7e20-42f0-a2bb-04cdc0c10388:

:ref:`file-scraper/b22c925e-7e20-42f0-a2bb-04cdc0c10388`
........................................................


**Validator output:**


.. code::


   MIME type application/pdf with version 1.0 is not supported.



----

.. _JHOVE-1.32.1-file-scraper/a4992834-6697-48b5-a104-e70c7dee22eb:

:ref:`file-scraper/a4992834-6697-48b5-a104-e70c7dee22eb`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:46:19+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_A-2b_payload_altered.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>12778</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="0" severity="error" id="PDF-HUL-86" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-86">No document catalog dictionary</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/0de7ba37-03da-4f5b-9928-404bdececd42:

:ref:`file-scraper/0de7ba37-03da-4f5b-9928-404bdececd42`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:46:25+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_A-2b_removed_xref.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>12785</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="12761" severity="error" id="PDF-HUL-33" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-33">Improperly nested dictionary delimiters</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/605fba04-371d-4de8-a1cc-a07bd4c80660:

:ref:`file-scraper/605fba04-371d-4de8-a1cc-a07bd4c80660`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:46:31+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_A-2b_wrong_version.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>12805</size>
     <format>PDF</format>
     <version>1.8</version>
     <status>Well-Formed, but not valid</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="0" severity="error" id="PDF-HUL-148" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-148">PDF minor version number is greater than 7.</message>
     </messages>
     <mimeType>application/pdf</mimeType>
     <properties>
      <property>
       <name>PDFMetadata</name>
       <values arity="List" type="Property">
       <property>
        <name>Objects</name>
        <values arity="Scalar" type="Integer">
         <value>21</value>
        </values>
       </property>
       <property>
        <name>FreeObjects</name>
        <values arity="Scalar" type="Integer">
         <value>1</value>
        </values>
       </property>
       <property>
        <name>IncrementalUpdates</name>
        <values arity="Scalar" type="Integer">
         <value>0</value>
        </values>
       </property>
       <property>
        <name>DocumentCatalog</name>
        <values arity="List" type="Property">
        <property>
         <name>PageLayout</name>
         <values arity="Scalar" type="String">
          <value>SinglePage</value>
         </values>
        </property>
        <property>
         <name>PageMode</name>
         <values arity="Scalar" type="String">
          <value>UseNone</value>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>Info</name>
        <values arity="List" type="Property">
        <property>
         <name>Title</name>
         <values arity="Scalar" type="String">
          <value>Title</value>
         </values>
        </property>
        <property>
         <name>Creator</name>
         <values arity="Scalar" type="String">
          <value>しひどぴづひ</value>
         </values>
        </property>
        <property>
         <name>Producer</name>
         <values arity="Scalar" type="String">
          <value>GPL Ghostscript 9.07</value>
         </values>
        </property>
        <property>
         <name>CreationDate</name>
         <values arity="Scalar" type="Date">
          <value>Thu Mar 07 01:08:36 EET 2019</value>
         </values>
        </property>
        <property>
         <name>ModDate</name>
         <values arity="Scalar" type="Date">
          <value>Thu Mar 07 01:08:36 EET 2019</value>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>ID</name>
        <values arity="Array" type="String">
         <value>0x2506570c2049b2b8594dabc8203e63a0</value>
         <value>0x2506570c2049b2b8594dabc8203e63a0</value>
        </values>
       </property>
       <property>
        <name>Filters</name>
        <values arity="List" type="Property">
        <property>
         <name>FilterPipeline</name>
         <values arity="Scalar" type="String">
          <value>FlateDecode</value>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>Fonts</name>
        <values arity="List" type="Property">
        <property>
         <name>Type0</name>
         <values arity="List" type="Property">
         <property>
          <name>Font</name>
          <values arity="List" type="Property">
          <property>
           <name>BaseFont</name>
           <values arity="Scalar" type="String">
            <value>XJHXBN+LiberationSerif-OneByteIdentityH</value>
           </values>
          </property>
          <property>
           <name>ToUnicode</name>
           <values arity="Scalar" type="Boolean">
            <value>true</value>
           </values>
          </property>
          </values>
         </property>
         </values>
        </property>
        <property>
         <name>CIDFontType2</name>
         <values arity="List" type="Property">
         <property>
          <name>Font</name>
          <values arity="List" type="Property">
          <property>
           <name>BaseFont</name>
           <values arity="Scalar" type="String">
            <value>XJHXBN+LiberationSerif</value>
           </values>
          </property>
          <property>
           <name>CIDSystemInfo</name>
           <values arity="List" type="Property">
           <property>
            <name>Registry</name>
            <values arity="Scalar" type="String">
             <value>Adobe</value>
            </values>
           </property>
           <property>
            <name>Registry</name>
            <values arity="Scalar" type="String">
             <value>Identity</value>
            </values>
           </property>
           <property>
            <name>Supplement</name>
            <values arity="Scalar" type="Integer">
             <value>0</value>
            </values>
           </property>
           </values>
          </property>
          <property>
           <name>FontDescriptor</name>
           <values arity="List" type="Property">
           <property>
            <name>FontName</name>
            <values arity="Scalar" type="String">
             <value>XJHXBN+LiberationSerif</value>
            </values>
           </property>
           <property>
            <name>Flags</name>
            <values arity="List" type="String">
             <value>Symbolic</value>
            </values>
           </property>
           <property>
            <name>FontBBox</name>
            <values arity="Array" type="Integer">
             <value>0</value>
             <value>-215</value>
             <value>717</value>
             <value>693</value>
            </values>
           </property>
           <property>
            <name>FontFile2</name>
            <values arity="Scalar" type="Boolean">
             <value>true</value>
            </values>
           </property>
           </values>
          </property>
          </values>
         </property>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>XMP</name>
        <values arity="Scalar" type="String">
         <value>&lt;?adobe-xap-filters esc="CRLF"?&gt;
   &lt;x:xmpmeta xmlns:x='adobe:ns:meta/' x:xmptk='XMP toolkit 2.9.1-13, framework 1.6'&gt;
   &lt;rdf:RDF xmlns:rdf='http://www.w3.org/1999/02/22-rdf-syntax-ns#' xmlns:iX='http://ns.adobe.com/iX/1.0/'&gt;
   &lt;rdf:Description rdf:about='' xmlns:pdf='http://ns.adobe.com/pdf/1.3/' pdf:Producer='GPL Ghostscript 9.07'/&gt;
   &lt;rdf:Description rdf:about='' xmlns:xmp='http://ns.adobe.com/xap/1.0/'&gt;&lt;xmp:ModifyDate&gt;2019-03-07T01:08:36+02:00&lt;/xmp:ModifyDate&gt;
   &lt;xmp:CreateDate&gt;2019-03-07T01:08:36+02:00&lt;/xmp:CreateDate&gt;
   &lt;xmp:CreatorTool&gt;Writer&lt;/xmp:CreatorTool&gt;&lt;/rdf:Description&gt;
   &lt;rdf:Description rdf:about='' xmlns:xapMM='http://ns.adobe.com/xap/1.0/mm/' xapMM:DocumentID='uuid:51e6bfa1-7881-11f4-0000-66494c0ba9dd'/&gt;
   &lt;rdf:Description rdf:about='' xmlns:dc='http://purl.org/dc/elements/1.1/' dc:format='application/pdf'&gt;&lt;dc:title&gt;&lt;rdf:Alt&gt;&lt;rdf:li xml:lang='x-default'&gt;Title&lt;/rdf:li&gt;&lt;/rdf:Alt&gt;&lt;/dc:title&gt;&lt;/rdf:Description&gt;
   &lt;rdf:Description rdf:about='' xmlns:pdfaid='http://www.aiim.org/pdfa/ns/id/' pdfaid:part='2' pdfaid:conformance='B'/&gt;&lt;/rdf:RDF&gt;
   &lt;/x:xmpmeta&gt;</value>
        </values>
       </property>
       <property>
        <name>Pages</name>
        <values arity="List" type="Property">
        <property>
         <name>Page</name>
         <values arity="List" type="Property">
         <property>
          <name>Sequence</name>
          <values arity="Scalar" type="Integer">
           <value>1</value>
          </values>
         </property>
         </values>
        </property>
        </values>
       </property>
       </values>
      </property>
     </properties>
    </repInfo>
   </jhove>
   MIME type application/pdf with version 1.8 is not supported.



----

.. _JHOVE-1.32.1-file-scraper/87af55ef-9b6e-4f05-8c04-3e146c310efe:

:ref:`file-scraper/87af55ef-9b6e-4f05-8c04-3e146c310efe`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:46:44+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_A-3b_payload_altered.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>12717</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="12251" severity="error" id="PDF-HUL-38" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-38">Invalid object definition</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/f1856ee2-1690-43f1-8902-516dd6ba077e:

:ref:`file-scraper/f1856ee2-1690-43f1-8902-516dd6ba077e`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:46:51+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_A-3b_removed_xref.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>12785</size>
     <format>PDF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="12761" severity="error" id="PDF-HUL-33" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-33">Improperly nested dictionary delimiters</message>
     </messages>
     <mimeType>application/pdf</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/467e9ad2-a091-4af1-b364-fee4ce6fa320:

:ref:`file-scraper/467e9ad2-a091-4af1-b364-fee4ce6fa320`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:46:58+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_pdf/invalid_A-3b_wrong_version.pdf">
     <reportingModule release="1.12.7" date="2024-08-22">PDF-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>12805</size>
     <format>PDF</format>
     <version>1.8</version>
     <status>Well-Formed, but not valid</status>
     <sigMatch>
     <module>PDF-hul</module>
     </sigMatch>
     <messages>
      <message offset="0" severity="error" id="PDF-HUL-148" infoLink="https://github.com/openpreserve/jhove/wiki/PDF-hul-Messages#pdf-hul-148">PDF minor version number is greater than 7.</message>
     </messages>
     <mimeType>application/pdf</mimeType>
     <properties>
      <property>
       <name>PDFMetadata</name>
       <values arity="List" type="Property">
       <property>
        <name>Objects</name>
        <values arity="Scalar" type="Integer">
         <value>21</value>
        </values>
       </property>
       <property>
        <name>FreeObjects</name>
        <values arity="Scalar" type="Integer">
         <value>1</value>
        </values>
       </property>
       <property>
        <name>IncrementalUpdates</name>
        <values arity="Scalar" type="Integer">
         <value>0</value>
        </values>
       </property>
       <property>
        <name>DocumentCatalog</name>
        <values arity="List" type="Property">
        <property>
         <name>PageLayout</name>
         <values arity="Scalar" type="String">
          <value>SinglePage</value>
         </values>
        </property>
        <property>
         <name>PageMode</name>
         <values arity="Scalar" type="String">
          <value>UseNone</value>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>Info</name>
        <values arity="List" type="Property">
        <property>
         <name>Title</name>
         <values arity="Scalar" type="String">
          <value>Title</value>
         </values>
        </property>
        <property>
         <name>Creator</name>
         <values arity="Scalar" type="String">
          <value>しひどぴづひ</value>
         </values>
        </property>
        <property>
         <name>Producer</name>
         <values arity="Scalar" type="String">
          <value>GPL Ghostscript 9.07</value>
         </values>
        </property>
        <property>
         <name>CreationDate</name>
         <values arity="Scalar" type="Date">
          <value>Thu Mar 07 01:08:36 EET 2019</value>
         </values>
        </property>
        <property>
         <name>ModDate</name>
         <values arity="Scalar" type="Date">
          <value>Thu Mar 07 01:08:36 EET 2019</value>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>ID</name>
        <values arity="Array" type="String">
         <value>0x2506570c2049b2b8594dabc8203e63a0</value>
         <value>0x2506570c2049b2b8594dabc8203e63a0</value>
        </values>
       </property>
       <property>
        <name>Filters</name>
        <values arity="List" type="Property">
        <property>
         <name>FilterPipeline</name>
         <values arity="Scalar" type="String">
          <value>FlateDecode</value>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>Fonts</name>
        <values arity="List" type="Property">
        <property>
         <name>Type0</name>
         <values arity="List" type="Property">
         <property>
          <name>Font</name>
          <values arity="List" type="Property">
          <property>
           <name>BaseFont</name>
           <values arity="Scalar" type="String">
            <value>XJHXBN+LiberationSerif-OneByteIdentityH</value>
           </values>
          </property>
          <property>
           <name>ToUnicode</name>
           <values arity="Scalar" type="Boolean">
            <value>true</value>
           </values>
          </property>
          </values>
         </property>
         </values>
        </property>
        <property>
         <name>CIDFontType2</name>
         <values arity="List" type="Property">
         <property>
          <name>Font</name>
          <values arity="List" type="Property">
          <property>
           <name>BaseFont</name>
           <values arity="Scalar" type="String">
            <value>XJHXBN+LiberationSerif</value>
           </values>
          </property>
          <property>
           <name>CIDSystemInfo</name>
           <values arity="List" type="Property">
           <property>
            <name>Registry</name>
            <values arity="Scalar" type="String">
             <value>Adobe</value>
            </values>
           </property>
           <property>
            <name>Registry</name>
            <values arity="Scalar" type="String">
             <value>Identity</value>
            </values>
           </property>
           <property>
            <name>Supplement</name>
            <values arity="Scalar" type="Integer">
             <value>0</value>
            </values>
           </property>
           </values>
          </property>
          <property>
           <name>FontDescriptor</name>
           <values arity="List" type="Property">
           <property>
            <name>FontName</name>
            <values arity="Scalar" type="String">
             <value>XJHXBN+LiberationSerif</value>
            </values>
           </property>
           <property>
            <name>Flags</name>
            <values arity="List" type="String">
             <value>Symbolic</value>
            </values>
           </property>
           <property>
            <name>FontBBox</name>
            <values arity="Array" type="Integer">
             <value>0</value>
             <value>-215</value>
             <value>717</value>
             <value>693</value>
            </values>
           </property>
           <property>
            <name>FontFile2</name>
            <values arity="Scalar" type="Boolean">
             <value>true</value>
            </values>
           </property>
           </values>
          </property>
          </values>
         </property>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>XMP</name>
        <values arity="Scalar" type="String">
         <value>&lt;?adobe-xap-filters esc="CRLF"?&gt;
   &lt;x:xmpmeta xmlns:x='adobe:ns:meta/' x:xmptk='XMP toolkit 2.9.1-13, framework 1.6'&gt;
   &lt;rdf:RDF xmlns:rdf='http://www.w3.org/1999/02/22-rdf-syntax-ns#' xmlns:iX='http://ns.adobe.com/iX/1.0/'&gt;
   &lt;rdf:Description rdf:about='' xmlns:pdf='http://ns.adobe.com/pdf/1.3/' pdf:Producer='GPL Ghostscript 9.07'/&gt;
   &lt;rdf:Description rdf:about='' xmlns:xmp='http://ns.adobe.com/xap/1.0/'&gt;&lt;xmp:ModifyDate&gt;2019-03-07T01:08:36+02:00&lt;/xmp:ModifyDate&gt;
   &lt;xmp:CreateDate&gt;2019-03-07T01:08:36+02:00&lt;/xmp:CreateDate&gt;
   &lt;xmp:CreatorTool&gt;Writer&lt;/xmp:CreatorTool&gt;&lt;/rdf:Description&gt;
   &lt;rdf:Description rdf:about='' xmlns:xapMM='http://ns.adobe.com/xap/1.0/mm/' xapMM:DocumentID='uuid:51e6bfa1-7881-11f4-0000-66494c0ba9dd'/&gt;
   &lt;rdf:Description rdf:about='' xmlns:dc='http://purl.org/dc/elements/1.1/' dc:format='application/pdf'&gt;&lt;dc:title&gt;&lt;rdf:Alt&gt;&lt;rdf:li xml:lang='x-default'&gt;Title&lt;/rdf:li&gt;&lt;/rdf:Alt&gt;&lt;/dc:title&gt;&lt;/rdf:Description&gt;
   &lt;rdf:Description rdf:about='' xmlns:pdfaid='http://www.aiim.org/pdfa/ns/id/' pdfaid:part='3' pdfaid:conformance='B'/&gt;&lt;/rdf:RDF&gt;
   &lt;/x:xmpmeta&gt;</value>
        </values>
       </property>
       <property>
        <name>Pages</name>
        <values arity="List" type="Property">
        <property>
         <name>Page</name>
         <values arity="List" type="Property">
         <property>
          <name>Sequence</name>
          <values arity="Scalar" type="Integer">
           <value>1</value>
          </values>
         </property>
         </values>
        </property>
        </values>
       </property>
       </values>
      </property>
     </properties>
    </repInfo>
   </jhove>
   MIME type application/pdf with version 1.8 is not supported.



----

.. _JHOVE-1.32.1-file-scraper/e102c6a4-1954-42b0-ad01-22ffdf2e7edc:

:ref:`file-scraper/e102c6a4-1954-42b0-ad01-22ffdf2e7edc`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   Found encoding declaration (:unav) from the file /corpus/file-scraper/tests/data/application_xhtml+xml/invalid_1.0_illegal_tags.xhtml, but UTF-8 was expected.
   MIME type (:unav) with version (:unav) is not supported.

Long output removed. Check manually.

----

.. _JHOVE-1.32.1-file-scraper/4bdbde3c-ab84-43c6-af2b-294437608814:

:ref:`file-scraper/4bdbde3c-ab84-43c6-af2b-294437608814`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:49:03+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/application_xhtml+xml/invalid_1.0_missing_closing_tag.xhtml">
     <reportingModule release="1.5.5" date="2024-08-22">XML-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>289</size>
     <format>XML</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>XML-hul</module>
     </sigMatch>
     <messages>
      <message subMessage="Line = 14, Column = 3." severity="error" id="XML-HUL-1" infoLink="https://github.com/openpreserve/jhove/wiki/XML-hul-Messages#xml-hul-1">SAXParseException: The element type "body" must be terminated by the matching end-tag "&lt;/body&gt;".</message>
     </messages>
     <mimeType>text/xml</mimeType>
    </repInfo>
   </jhove>
   Found encoding declaration (:unav) from the file /corpus/file-scraper/tests/data/application_xhtml+xml/invalid_1.0_missing_closing_tag.xhtml, but UTF-8 was expected.
   MIME type (:unav) with version (:unav) is not supported.



----

.. _JHOVE-1.32.1-corpus/file/406e5d9c-da24-479b-a38f-be6d9cb8603a:

:ref:`corpus/file/406e5d9c-da24-479b-a38f-be6d9cb8603a`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:49:40+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/audio_x-wav/invalid_2_bwf_data_bytes_missing.wav">
     <reportingModule release="1.8.3" date="2024-03-05">WAVE-hul</reportingModule>
     <lastModified>2026-06-26T14:40:53+03:00</lastModified>
     <size>76717</size>
     <format>WAVE</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>WAVE-hul</module>
     </sigMatch>
     <messages>
      <message subMessage="Character = 0x03" offset="75856" severity="error" id="IFF-HUL-1" infoLink="https://github.com/openpreserve/jhove/wiki/WAVE-hul-Messages#iff-hul-1">Chunk ID character outside printable ASCII range</message>
      <message subMessage="Chunk = &quot;RIFF&quot;; Bytes = 860; Null = false" offset="75857" severity="info" id="WAVE-HUL-26" infoLink="https://github.com/openpreserve/jhove/wiki/WAVE-hul-Messages#wave-hul-26">Ignored unrecognized data remaining in chunk</message>
     </messages>
     <mimeType>audio/vnd.wave; codec=1</mimeType>
     <profiles>
      <profile>PCMWAVEFORMAT</profile>
     </profiles>
     <properties>
      <property>
       <name>WAVEMetadata</name>
       <values arity="List" type="Property">
       <property>
        <name>AESAudioMetadata</name>
        <values arity="Scalar" type="AESAudioMetadata">
         <value>
         <aes:audioObject xmlns:aes="http://www.aes.org/audioObject" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" ID="J4" analogDigitalFlag="FILE_DIGITAL" disposition="Validated by JHOVE" schemaVersion="1.0.0">
          <aes:format specificationVersion="">WAVE</aes:format>
          <aes:audioDataEncoding>PCM audio in integer format</aes:audioDataEncoding>
          <aes:byteOrder>LITTLE_ENDIAN</aes:byteOrder>
          <aes:firstSampleOffset>78</aes:firstSampleOffset>
          <aes:use useType="OTHER" otherType="JHOVE_validation"/>
          <aes:primaryIdentifier identifierType="FILE_NAME">/corpus/file-scraper/tests/data/audio_x-wav/invalid_2_bwf_data_bytes_missing.wav</aes:primaryIdentifier>
          <aes:face direction="NONE" ID="J3" audioObjectRef="J4" label="Face">
           <aes:timeline>
            <aes:startTime editRate="44100" factorNumerator="1" factorDenominator="1">0</aes:startTime>
            <aes:duration editRate="44100" factorNumerator="1" factorDenominator="1">37888</aes:duration>
           </aes:timeline>
           <aes:region ID="J2" formatRef="J1" faceRef="J3" label="BuiltByJHOVE">
            <aes:timeRange>
             <aes:startTime editRate="44100" factorNumerator="1" factorDenominator="1">0</aes:startTime>
             <aes:duration editRate="44100" factorNumerator="1" factorDenominator="1">37888</aes:duration>
            </aes:timeRange>
            <aes:numChannels>2</aes:numChannels>
            <aes:stream ID="J90" label="JHOVE" faceRegionRef="J2">
             <aes:channelAssignment channelNum="0"/>
            </aes:stream>
            <aes:stream ID="J91" label="JHOVE" faceRegionRef="J2">
             <aes:channelAssignment channelNum="1"/>
            </aes:stream>
           </aes:region>
          </aes:face>
          <aes:formatList>
           <aes:formatRegion ID="J1" xsi:type="aes:formatRegionType" ownerRef="J2" label="JHOVE">
            <aes:bitDepth>8</aes:bitDepth>
            <aes:sampleRate>44100</aes:sampleRate>
           </aes:formatRegion>
          </aes:formatList>
         </aes:audioObject>
         </value>
        </values>
       </property>
       <property>
        <name>CompressionCode</name>
        <values arity="Scalar" type="String">
         <value>PCM audio in integer format</value>
        </values>
       </property>
       <property>
        <name>AverageBytesPerSecond</name>
        <values arity="Scalar" type="Long">
         <value>88200</value>
        </values>
       </property>
       <property>
        <name>BlockAlign</name>
        <values arity="Scalar" type="Integer">
         <value>2</value>
        </values>
       </property>
       <property>
        <name>ListInfo</name>
        <values arity="List" type="Property">
        <property>
         <name>Software</name>
         <values arity="Scalar" type="String">
          <value>Lavf56.40.101</value>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>Data</name>
        <values arity="Scalar" type="Property">
        <property>
         <name>DataLength</name>
         <values arity="Scalar" type="Long">
          <value>75776</value>
         </values>
        </property>
        </values>
       </property>
       </values>
      </property>
     </properties>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/1e21bb99-c686-4e5f-858f-f5a857a29c86:

:ref:`corpus/file/1e21bb99-c686-4e5f-858f-f5a857a29c86`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:49:42+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/audio_x-wav/invalid_2_bwf_RIFF_edited.wav">
     <reportingModule release="1.8.3" date="2024-03-05">WAVE-hul</reportingModule>
     <lastModified>2026-06-26T14:40:53+03:00</lastModified>
     <size>76720</size>
     <format>WAVE</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>WAVE-hul</module>
     </sigMatch>
     <messages>
      <message severity="error" id="WAVE-HUL-5" infoLink="https://github.com/openpreserve/jhove/wiki/WAVE-hul-Messages#wave-hul-5">No Format chunk found</message>
      <message offset="16" severity="error" id="WAVE-HUL-6" infoLink="https://github.com/openpreserve/jhove/wiki/WAVE-hul-Messages#wave-hul-6">Invalid chunk size</message>
      <message subMessage="Chunk = &quot;RIFF&quot;; Bytes = 76700; Null = false" offset="20" severity="info" id="WAVE-HUL-26" infoLink="https://github.com/openpreserve/jhove/wiki/WAVE-hul-Messages#wave-hul-26">Ignored unrecognized data remaining in chunk</message>
     </messages>
     <mimeType>audio/vnd.wave</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/5e601373-3d79-4d3c-bf18-621440677296:

:ref:`corpus/file/5e601373-3d79-4d3c-bf18-621440677296`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:49:43+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/audio_x-wav/invalid__data_bytes_missing.wav">
     <reportingModule release="1.8.3" date="2024-03-05">WAVE-hul</reportingModule>
     <lastModified>2026-06-26T14:40:53+03:00</lastModified>
     <size>75851</size>
     <format>WAVE</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>WAVE-hul</module>
     </sigMatch>
     <messages>
      <message subMessage="Bytes missing = 3; Truncated chunk = &quot;data&quot;" offset="75851" severity="error" id="WAVE-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/WAVE-hul-Messages#wave-hul-3">Unexpected end of file</message>
     </messages>
     <mimeType>audio/vnd.wave; codec=1</mimeType>
     <profiles>
      <profile>PCMWAVEFORMAT</profile>
     </profiles>
     <properties>
      <property>
       <name>WAVEMetadata</name>
       <values arity="List" type="Property">
       <property>
        <name>AESAudioMetadata</name>
        <values arity="Scalar" type="AESAudioMetadata">
         <value>
         <aes:audioObject xmlns:aes="http://www.aes.org/audioObject" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" ID="J4" analogDigitalFlag="FILE_DIGITAL" disposition="Validated by JHOVE" schemaVersion="1.0.0">
          <aes:format specificationVersion="">WAVE</aes:format>
          <aes:audioDataEncoding>PCM audio in integer format</aes:audioDataEncoding>
          <aes:byteOrder>LITTLE_ENDIAN</aes:byteOrder>
          <aes:firstSampleOffset>78</aes:firstSampleOffset>
          <aes:use useType="OTHER" otherType="JHOVE_validation"/>
          <aes:primaryIdentifier identifierType="FILE_NAME">/corpus/file-scraper/tests/data/audio_x-wav/invalid__data_bytes_missing.wav</aes:primaryIdentifier>
          <aes:face direction="NONE" ID="J3" audioObjectRef="J4" label="Face">
           <aes:timeline>
            <aes:startTime editRate="44100" factorNumerator="1" factorDenominator="1">0</aes:startTime>
            <aes:duration editRate="44100" factorNumerator="1" factorDenominator="1">37888</aes:duration>
           </aes:timeline>
           <aes:region ID="J2" formatRef="J1" faceRef="J3" label="BuiltByJHOVE">
            <aes:timeRange>
             <aes:startTime editRate="44100" factorNumerator="1" factorDenominator="1">0</aes:startTime>
             <aes:duration editRate="44100" factorNumerator="1" factorDenominator="1">37888</aes:duration>
            </aes:timeRange>
            <aes:numChannels>2</aes:numChannels>
            <aes:stream ID="J90" label="JHOVE" faceRegionRef="J2">
             <aes:channelAssignment channelNum="0"/>
            </aes:stream>
            <aes:stream ID="J91" label="JHOVE" faceRegionRef="J2">
             <aes:channelAssignment channelNum="1"/>
            </aes:stream>
           </aes:region>
          </aes:face>
          <aes:formatList>
           <aes:formatRegion ID="J1" xsi:type="aes:formatRegionType" ownerRef="J2" label="JHOVE">
            <aes:bitDepth>8</aes:bitDepth>
            <aes:sampleRate>44100</aes:sampleRate>
           </aes:formatRegion>
          </aes:formatList>
         </aes:audioObject>
         </value>
        </values>
       </property>
       <property>
        <name>CompressionCode</name>
        <values arity="Scalar" type="String">
         <value>PCM audio in integer format</value>
        </values>
       </property>
       <property>
        <name>AverageBytesPerSecond</name>
        <values arity="Scalar" type="Long">
         <value>88200</value>
        </values>
       </property>
       <property>
        <name>BlockAlign</name>
        <values arity="Scalar" type="Integer">
         <value>2</value>
        </values>
       </property>
       <property>
        <name>ListInfo</name>
        <values arity="List" type="Property">
        <property>
         <name>Software</name>
         <values arity="Scalar" type="String">
          <value>Lavf56.40.101</value>
         </values>
        </property>
        </values>
       </property>
       <property>
        <name>Data</name>
        <values arity="Scalar" type="Property">
        <property>
         <name>DataLength</name>
         <values arity="Scalar" type="Long">
          <value>75776</value>
         </values>
        </property>
        </values>
       </property>
       </values>
      </property>
     </properties>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/7b474fe4-ceba-46c0-9605-583dd8b56783:

:ref:`corpus/file/7b474fe4-ceba-46c0-9605-583dd8b56783`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:49:45+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/audio_x-wav/invalid__RIFF_edited.wav">
     <reportingModule release="1.8.3" date="2024-03-05">WAVE-hul</reportingModule>
     <lastModified>2026-06-26T14:40:53+03:00</lastModified>
     <size>75853</size>
     <format>WAVE</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>WAVE-hul</module>
     </sigMatch>
     <messages>
      <message severity="error" id="WAVE-HUL-5" infoLink="https://github.com/openpreserve/jhove/wiki/WAVE-hul-Messages#wave-hul-5">No Format chunk found</message>
      <message offset="16" severity="error" id="WAVE-HUL-6" infoLink="https://github.com/openpreserve/jhove/wiki/WAVE-hul-Messages#wave-hul-6">Invalid chunk size</message>
      <message subMessage="Chunk = &quot;RIFF&quot;; Bytes = 75833; Null = false" offset="20" severity="info" id="WAVE-HUL-26" infoLink="https://github.com/openpreserve/jhove/wiki/WAVE-hul-Messages#wave-hul-26">Ignored unrecognized data remaining in chunk</message>
     </messages>
     <mimeType>audio/vnd.wave</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/8fbb8c2c-8c86-40ea-9343-cebe426e6309:

:ref:`corpus/file/8fbb8c2c-8c86-40ea-9343-cebe426e6309`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:49:48+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/image_gif/invalid_1987a_broken_header.gif">
     <reportingModule release="1.4.3" date="2022-04-22">GIF-hul</reportingModule>
     <lastModified>2026-06-26T14:40:53+03:00</lastModified>
     <size>274</size>
     <format>GIF</format>
     <status>Not well-formed</status>
     <messages>
      <message offset="0" severity="error" id="GIF-HUL-4" infoLink="https://github.com/openpreserve/jhove/wiki/GIF-hul-Messages#gif-hul-4">Invalid GIF header</message>
     </messages>
     <mimeType>image/gif</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/79f4b2b7-9eac-4352-a188-91c1e50ceeab:

:ref:`corpus/file/79f4b2b7-9eac-4352-a188-91c1e50ceeab`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:49:50+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/image_gif/invalid_1987a_truncated.gif">
     <reportingModule release="1.4.3" date="2022-04-22">GIF-hul</reportingModule>
     <lastModified>2026-06-26T14:40:53+03:00</lastModified>
     <size>270</size>
     <format>GIF</format>
     <version>87a</version>
     <status>Not well-formed</status>
     <sigMatch>
     <module>GIF-hul</module>
     </sigMatch>
     <messages>
      <message subMessage="Type = 0" offset="206" severity="error" id="GIF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/GIF-hul-Messages#gif-hul-2">Unknown data block type</message>
     </messages>
     <mimeType>image/gif</mimeType>
     <profiles>
      <profile>GIF 87a</profile>
     </profiles>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/b2c7ca67-2919-46d7-8d3c-86926605ef80:

:ref:`corpus/file/b2c7ca67-2919-46d7-8d3c-86926605ef80`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:49:51+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/image_gif/invalid_1989a_broken_header.gif">
     <reportingModule release="1.4.3" date="2022-04-22">GIF-hul</reportingModule>
     <lastModified>2026-06-26T14:40:53+03:00</lastModified>
     <size>925</size>
     <format>GIF</format>
     <status>Not well-formed</status>
     <messages>
      <message offset="0" severity="error" id="GIF-HUL-4" infoLink="https://github.com/openpreserve/jhove/wiki/GIF-hul-Messages#gif-hul-4">Invalid GIF header</message>
     </messages>
     <mimeType>image/gif</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/866f401f-f48d-4c94-802c-39a56bfa6017:

:ref:`corpus/file/866f401f-f48d-4c94-802c-39a56bfa6017`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:49:52+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/image_gif/invalid_1989a_truncated.gif">
     <reportingModule release="1.4.3" date="2022-04-22">GIF-hul</reportingModule>
     <lastModified>2026-06-26T14:40:53+03:00</lastModified>
     <size>921</size>
     <format>GIF</format>
     <version>89a</version>
     <status>Not well-formed</status>
     <sigMatch>
     <module>GIF-hul</module>
     </sigMatch>
     <messages>
      <message subMessage="Type = 0" offset="809" severity="error" id="GIF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/GIF-hul-Messages#gif-hul-2">Unknown data block type</message>
     </messages>
     <mimeType>image/gif</mimeType>
     <profiles>
      <profile>GIF 89a</profile>
     </profiles>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-file-scraper/09c3deaa-0d7d-48b2-b651-422995356f6b:

:ref:`file-scraper/09c3deaa-0d7d-48b2-b651-422995356f6b`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:49:55+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/image_jpeg/invalid_1.01_data_changed.jpg">
     <reportingModule release="1.5.4" date="2023-03-16">JPEG-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>337</size>
     <format>JPEG</format>
     <version>1.01</version>
     <status>Not well-formed</status>
     <sigMatch>
     <module>JPEG-hul</module>
     </sigMatch>
     <messages>
      <message offset="334" severity="error" id="JPEG-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/JPEG-hul-Messages#jpeg-hul-2">Unexpected end of file</message>
     </messages>
     <mimeType>image/jpeg</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/6adc1ec3-16fd-480c-b742-16c8842b74cf:

:ref:`corpus/file/6adc1ec3-16fd-480c-b742-16c8842b74cf`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   No CRS definition found or CRS definition is invalid.

Long output removed. Check manually.

----

.. _JHOVE-1.32.1-corpus/file/6b24ee7a-8e2b-43fc-bc93-c77711274745:

:ref:`corpus/file/6b24ee7a-8e2b-43fc-bc93-c77711274745`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   Invalid EPSG code
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:50:09+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/image_tiff/invalid_1.1_geotiff_invalid_epsg.tif">
     <reportingModule release="1.9.5" date="2024-08-22">TIFF-hul</reportingModule>
     <lastModified>2026-09-09T16:35:55+03:00</lastModified>
     <size>2011946</size>
     <format>TIFF</format>
     <version>6.0</version>
     <status>Well-Formed and valid</status>
     <sigMatch>
     <module>TIFF-hul</module>
     </sigMatch>
     <messages>
      <message offset="2182" severity="info" id="TIFF-HUL-12" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-12">Unknown TIFF IFD tag: 42113</message>
     </messages>
     <mimeType>image/tiff</mimeType>
     <profiles>
      <profile>Baseline GeoTIFF 1.0</profile>
     </profiles>
     <properties>
      <property>
       <name>TIFFMetadata</name>
       <values arity="Array" type="Property">
       <property>
        <name>ByteOrder</name>
        <values arity="Scalar" type="String">
         <value>little-endian</value>
        </values>
       </property>
       <property>
        <name>IFDs</name>
        <values arity="List" type="Property">
        <property>
         <name>Number</name>
         <values arity="Scalar" type="Integer">
          <value>1</value>
         </values>
        </property>
        <property>
         <name>IFD</name>
         <values arity="Array" type="Property">
         <property>
          <name>Offset</name>
          <values arity="Scalar" type="Long">
           <value>8</value>
          </values>
         </property>
         <property>
          <name>Type</name>
          <values arity="Scalar" type="String">
           <value>TIFF</value>
          </values>
         </property>
         <property>
          <name>Entries</name>
          <values arity="List" type="Property">
          <property>
           <name>NisoImageMetadata</name>
           <values arity="Scalar" type="NISOImageMetadata">
            <value>
          <mix:mix xmlns:mix="http://www.loc.gov/mix/v20" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.loc.gov/mix/v20 http://www.loc.gov/standards/mix/mix20/mix20.xsd">
           <mix:BasicDigitalObjectInformation>
            <mix:ObjectIdentifier>
             <mix:objectIdentifierType>JHOVE</mix:objectIdentifierType>
            </mix:ObjectIdentifier>
            <mix:FormatDesignation>
             <mix:formatName>image/tiff</mix:formatName>
            </mix:FormatDesignation>
            <mix:byteOrder>little endian</mix:byteOrder>
            <mix:Compression>
             <mix:compressionScheme>Uncompressed</mix:compressionScheme>
            </mix:Compression>
           </mix:BasicDigitalObjectInformation>
           <mix:BasicImageInformation>
            <mix:BasicImageCharacteristics>
             <mix:imageWidth>678</mix:imageWidth>
             <mix:imageHeight>741</mix:imageHeight>
             <mix:PhotometricInterpretation>
              <mix:colorSpace>BlackIsZero</mix:colorSpace>
             </mix:PhotometricInterpretation>
            </mix:BasicImageCharacteristics>
           </mix:BasicImageInformation>
           <mix:ImageCaptureMetadata>
            <mix:orientation>normal*</mix:orientation>
           </mix:ImageCaptureMetadata>
           <mix:ImageAssessmentMetadata>
            <mix:ImageColorEncoding>
             <mix:BitsPerSample>
              <mix:bitsPerSampleValue>32</mix:bitsPerSampleValue>
              <mix:bitsPerSampleUnit>integer</mix:bitsPerSampleUnit>
             </mix:BitsPerSample>
             <mix:samplesPerPixel>1</mix:samplesPerPixel>
            </mix:ImageColorEncoding>
           </mix:ImageAssessmentMetadata>
          </mix:mix>
            </value>
           </values>
          </property>
          <property>
           <name>NewSubfileType</name>
           <values arity="Scalar" type="Long">
            <value>0</value>
           </values>
          </property>
          <property>
           <name>SampleFormat</name>
           <values arity="Array" type="Integer">
            <value>3</value>
           </values>
          </property>
          <property>
           <name>MinSampleValue</name>
           <values arity="Array" type="Integer">
            <value>0</value>
           </values>
          </property>
          <property>
           <name>MaxSampleValue</name>
           <values arity="Array" type="Integer">
            <value>0</value>
           </values>
          </property>
          <property>
           <name>Threshholding</name>
           <values arity="Scalar" type="Integer">
            <value>1</value>
           </values>
          </property>
          <property>
           <name>StripOffsets</name>
           <values arity="Array" type="Long">
            <value>2354</value>
            <value>10490</value>
            <value>18626</value>
            <value>26762</value>
            <value>34898</value>
            <value>43034</value>
            <value>51170</value>
            <value>59306</value>
            <value>67442</value>
            <value>75578</value>
            <value>83714</value>
            <value>91850</value>
            <value>99986</value>
            <value>108122</value>
            <value>116258</value>
            <value>124394</value>
            <value>132530</value>
            <value>140666</value>
            <value>148802</value>
            <value>156938</value>
            <value>165074</value>
            <value>173210</value>
            <value>181346</value>
            <value>189482</value>
            <value>197618</value>
            <value>205754</value>
            <value>213890</value>
            <value>222026</value>
            <value>230162</value>
            <value>238298</value>
            <value>246434</value>
            <value>254570</value>
            <value>262706</value>
            <value>270842</value>
            <value>278978</value>
            <value>287114</value>
            <value>295250</value>
            <value>303386</value>
            <value>311522</value>
            <value>319658</value>
            <value>327794</value>
            <value>335930</value>
            <value>344066</value>
            <value>352202</value>
            <value>360338</value>
            <value>368474</value>
            <value>376610</value>
            <value>384746</value>
            <value>392882</value>
            <value>401018</value>
            <value>409154</value>
            <value>417290</value>
            <value>425426</value>
            <value>433562</value>
            <value>441698</value>
            <value>449834</value>
            <value>457970</value>
            <value>466106</value>
            <value>474242</value>
            <value>482378</value>
            <value>490514</value>
            <value>498650</value>
            <value>506786</value>
            <value>514922</value>
            <value>523058</value>
            <value>531194</value>
            <value>539330</value>
            <value>547466</value>
            <value>555602</value>
            <value>563738</value>
            <value>571874</value>
            <value>580010</value>
            <value>588146</value>
            <value>596282</value>
            <value>604418</value>
            <value>612554</value>
            <value>620690</value>
            <value>628826</value>
            <value>636962</value>
            <value>645098</value>
            <value>653234</value>
            <value>661370</value>
            <value>669506</value>
            <value>677642</value>
            <value>685778</value>
            <value>693914</value>
            <value>702050</value>
            <value>710186</value>
            <value>718322</value>
            <value>726458</value>
            <value>734594</value>
            <value>742730</value>
            <value>750866</value>
            <value>759002</value>
            <value>767138</value>
            <value>775274</value>
            <value>783410</value>
            <value>791546</value>
            <value>799682</value>
            <value>807818</value>
            <value>815954</value>
            <value>824090</value>
            <value>832226</value>
            <value>840362</value>
            <value>848498</value>
            <value>856634</value>
            <value>864770</value>
            <value>872906</value>
            <value>881042</value>
            <value>889178</value>
            <value>897314</value>
            <value>905450</value>
            <value>913586</value>
            <value>921722</value>
            <value>929858</value>
            <value>937994</value>
            <value>946130</value>
            <value>954266</value>
            <value>962402</value>
            <value>970538</value>
            <value>978674</value>
            <value>986810</value>
            <value>994946</value>
            <value>1003082</value>
            <value>1011218</value>
            <value>1019354</value>
            <value>1027490</value>
            <value>1035626</value>
            <value>1043762</value>
            <value>1051898</value>
            <value>1060034</value>
            <value>1068170</value>
            <value>1076306</value>
            <value>1084442</value>
            <value>1092578</value>
            <value>1100714</value>
            <value>1108850</value>
            <value>1116986</value>
            <value>1125122</value>
            <value>1133258</value>
            <value>1141394</value>
            <value>1149530</value>
            <value>1157666</value>
            <value>1165802</value>
            <value>1173938</value>
            <value>1182074</value>
            <value>1190210</value>
            <value>1198346</value>
            <value>1206482</value>
            <value>1214618</value>
            <value>1222754</value>
            <value>1230890</value>
            <value>1239026</value>
            <value>1247162</value>
            <value>1255298</value>
            <value>1263434</value>
            <value>1271570</value>
            <value>1279706</value>
            <value>1287842</value>
            <value>1295978</value>
            <value>1304114</value>
            <value>1312250</value>
            <value>1320386</value>
            <value>1328522</value>
            <value>1336658</value>
            <value>1344794</value>
            <value>1352930</value>
            <value>1361066</value>
            <value>1369202</value>
            <value>1377338</value>
            <value>1385474</value>
            <value>1393610</value>
            <value>1401746</value>
            <value>1409882</value>
            <value>1418018</value>
            <value>1426154</value>
            <value>1434290</value>
            <value>1442426</value>
            <value>1450562</value>
            <value>1458698</value>
            <value>1466834</value>
            <value>1474970</value>
            <value>1483106</value>
            <value>1491242</value>
            <value>1499378</value>
            <value>1507514</value>
            <value>1515650</value>
            <value>1523786</value>
            <value>1531922</value>
            <value>1540058</value>
            <value>1548194</value>
            <value>1556330</value>
            <value>1564466</value>
            <value>1572602</value>
            <value>1580738</value>
            <value>1588874</value>
            <value>1597010</value>
            <value>1605146</value>
            <value>1613282</value>
            <value>1621418</value>
            <value>1629554</value>
            <value>1637690</value>
            <value>1645826</value>
            <value>1653962</value>
            <value>1662098</value>
            <value>1670234</value>
            <value>1678370</value>
            <value>1686506</value>
            <value>1694642</value>
            <value>1702778</value>
            <value>1710914</value>
            <value>1719050</value>
            <value>1727186</value>
            <value>1735322</value>
            <value>1743458</value>
            <value>1751594</value>
            <value>1759730</value>
            <value>1767866</value>
            <value>1776002</value>
            <value>1784138</value>
            <value>1792274</value>
            <value>1800410</value>
            <value>1808546</value>
            <value>1816682</value>
            <value>1824818</value>
            <value>1832954</value>
            <value>1841090</value>
            <value>1849226</value>
            <value>1857362</value>
            <value>1865498</value>
            <value>1873634</value>
            <value>1881770</value>
            <value>1889906</value>
            <value>1898042</value>
            <value>1906178</value>
            <value>1914314</value>
            <value>1922450</value>
            <value>1930586</value>
            <value>1938722</value>
            <value>1946858</value>
            <value>1954994</value>
            <value>1963130</value>
            <value>1971266</value>
            <value>1979402</value>
            <value>1987538</value>
            <value>1995674</value>
            <value>2003810</value>
           </values>
          </property>
          <property>
           <name>RowsPerStrip</name>
           <values arity="Scalar" type="Long">
            <value>3</value>
           </values>
          </property>
          <property>
           <name>StripByteCounts</name>
           <values arity="Array" type="Long">
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
            <value>8136</value>
           </values>
          </property>
          <property>
           <name>PlanarConfiguration</name>
           <values arity="Scalar" type="Integer">
            <value>1</value>
           </values>
          </property>
          <property>
           <name>TIFFITProperties</name>
           <values arity="List" type="Property">
           <property>
            <name>BackgroundColorIndicator</name>
            <values arity="Scalar" type="String">
             <value>background not defined</value>
            </values>
           </property>
           <property>
            <name>ImageColorIndicator</name>
            <values arity="Scalar" type="String">
             <value>image not defined</value>
            </values>
           </property>
           <property>
            <name>TransparencyIndicator</name>
            <values arity="Scalar" type="String">
             <value>no transparency</value>
            </values>
           </property>
           <property>
            <name>PixelIntensityRange</name>
            <values arity="Array" type="Integer">
             <value>0</value>
             <value>0</value>
            </values>
           </property>
           <property>
            <name>RasterPadding</name>
            <values arity="Scalar" type="String">
             <value>1 byte</value>
            </values>
           </property>
           <property>
            <name>BitsPerRunLength</name>
            <values arity="Scalar" type="Integer">
             <value>8</value>
            </values>
           </property>
           <property>
            <name>BitsPerExtendedRunLength</name>
            <values arity="Scalar" type="Integer">
             <value>16</value>
            </values>
           </property>
           </values>
          </property>
          <property>
           <name>GeoTIFFProperties</name>
           <values arity="List" type="Property">
           <property>
            <name>GeoKeyDirectory</name>
            <values arity="List" type="Property">
            <property>
             <name>Version</name>
             <values arity="Scalar" type="Integer">
              <value>1</value>
             </values>
            </property>
            <property>
             <name>Revision</name>
             <values arity="Scalar" type="String">
              <value>1.0</value>
             </values>
            </property>
            <property>
             <name>NumberOfKeys</name>
             <values arity="Scalar" type="Integer">
              <value>7</value>
             </values>
            </property>
            <property>
             <name>GTModelType</name>
             <values arity="Scalar" type="String">
              <value>Projection coordinate system</value>
             </values>
            </property>
            <property>
             <name>GTRasterType</name>
             <values arity="Scalar" type="String">
              <value>Pixel is area</value>
             </values>
            </property>
            <property>
             <name>GTCitation</name>
             <values arity="Scalar" type="String">
              <value>ETRS89 / TM35FIN(E,N)</value>
             </values>
            </property>
            <property>
             <name>GeogCitation</name>
             <values arity="Scalar" type="String">
              <value>ETRS89</value>
             </values>
            </property>
            <property>
             <name>GeogAngularUnits</name>
             <values arity="Scalar" type="String">
              <value>Degree</value>
             </values>
            </property>
            <property>
             <name>ProjectedCSType</name>
             <values arity="Scalar" type="String">
              <value>Undefined</value>
             </values>
            </property>
            <property>
             <name>ProjLinearUnits</name>
             <values arity="Scalar" type="String">
              <value>Meter</value>
             </values>
            </property>
            </values>
           </property>
           <property>
            <name>ModelTiepointTag</name>
            <values arity="Array" type="Double">
             <value>0.0</value>
             <value>0.0</value>
             <value>0.0</value>
             <value>378900.0</value>
             <value>6673490.0</value>
             <value>0.0</value>
            </values>
           </property>
           <property>
            <name>ModelPixelScaleTag</name>
            <values arity="Array" type="Double">
             <value>2.0</value>
             <value>2.0</value>
             <value>0.0</value>
            </values>
           </property>
           </values>
          </property>
          </values>
         </property>
         </values>
        </property>
        </values>
       </property>
       </values>
      </property>
     </properties>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/57a7fca8-27fc-4a80-b286-b770bc182d1d:

:ref:`corpus/file/57a7fca8-27fc-4a80-b286-b770bc182d1d`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:50:11+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/image_tiff/invalid_1.1_geotiff_wrong_tag_order.tif">
     <reportingModule release="1.9.5" date="2024-08-22">TIFF-hul</reportingModule>
     <lastModified>2026-09-09T16:35:55+03:00</lastModified>
     <size>2011946</size>
     <format>TIFF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>TIFF-hul</module>
     </sigMatch>
     <messages>
      <message severity="error" id="TIFF-HUL-7" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-7">Type mismatch for tag 34735; expecting 3, saw 12</message>
     </messages>
     <mimeType>image/tiff</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/a86e7a9e-e099-489a-b399-3eb1a500d7c9:

:ref:`corpus/file/a86e7a9e-e099-489a-b399-3eb1a500d7c9`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:50:12+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/image_tiff/invalid_1.1_geotiff_zero_pixel_size.tif">
     <reportingModule release="1.9.5" date="2024-08-22">TIFF-hul</reportingModule>
     <lastModified>2026-09-09T16:35:55+03:00</lastModified>
     <size>2011945</size>
     <format>TIFF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>TIFF-hul</module>
     </sigMatch>
     <messages>
      <message offset="3355443200" severity="error" id="TIFF-HUL-1" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-1">Premature EOF</message>
      <message offset="154" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 0, Tag = 0" offset="156" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 0" offset="168" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 44800, Tag = 8" offset="180" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 8192, Tag = 903" offset="192" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
     </messages>
     <mimeType>image/tiff</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/95040a99-efbf-4e85-989e-e54f46e304f8:

:ref:`corpus/file/95040a99-efbf-4e85-989e-e54f46e304f8`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:50:13+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/image_tiff/invalid_6.0_payload_altered.tif">
     <reportingModule release="1.9.5" date="2024-08-22">TIFF-hul</reportingModule>
     <lastModified>2026-06-26T14:40:53+03:00</lastModified>
     <size>523</size>
     <format>TIFF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>TIFF-hul</module>
     </sigMatch>
     <messages>
      <message severity="error" id="TIFF-HUL-59" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-59">IFD offset not word-aligned: 16777985</message>
      <message offset="16777985" severity="error" id="TIFF-HUL-1" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-1">Premature EOF</message>
     </messages>
     <mimeType>image/tiff</mimeType>
    </repInfo>
   </jhove>



----

.. _JHOVE-1.32.1-corpus/file/64ffd610-755a-4b5b-8896-d152257dd24e:

:ref:`corpus/file/64ffd610-755a-4b5b-8896-d152257dd24e`
.......................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:50:27+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/image_x-adobe-dng/invalid_1.4_edited_header.dng">
     <reportingModule release="1.9.5" date="2024-08-22">TIFF-hul</reportingModule>
     <lastModified>2026-06-26T14:40:53+03:00</lastModified>
     <size>286677</size>
     <format>TIFF</format>
     <status>Not well-formed</status>
     <sigMatch>
     <module>TIFF-hul</module>
     </sigMatch>
     <messages>
      <message offset="2229097383" severity="info" id="TIFF-HUL-12" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-12">Unknown TIFF IFD tag: 0</message>
      <message offset="3247173266" severity="info" id="TIFF-HUL-12" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-12">Unknown TIFF IFD tag: 0</message>
      <message severity="error" id="TIFF-HUL-8" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-8">Type mismatch for tag 257; expecting 3 or 4, saw 1</message>
      <message offset="3" severity="info" id="TIFF-HUL-12" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-12">Unknown TIFF IFD tag: 0</message>
      <message subMessage="Type = 2314, Tag = 50721" offset="324" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="334" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 8192, Tag = 0" offset="336" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 8704, Tag = 26" offset="348" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 2304, Tag = 2758" offset="360" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="370" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 26624, Tag = 0" offset="372" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 8960, Tag = 26" offset="384" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 2304, Tag = 2758" offset="396" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="406" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 45056, Tag = 0" offset="408" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 9216, Tag = 26" offset="420" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 2304, Tag = 2758" offset="432" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="442" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 63488, Tag = 0" offset="444" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 9984, Tag = 26" offset="456" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 768, Tag = 1478" offset="468" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="478" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 16384, Tag = 0" offset="480" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 10240, Tag = 27" offset="492" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 768, Tag = 1478" offset="504" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="514" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 22528, Tag = 0" offset="516" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 10752, Tag = 27" offset="528" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 2758" offset="540" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="550" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 28672, Tag = 0" offset="552" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 11008, Tag = 27" offset="564" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 1478" offset="576" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="586" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 30720, Tag = 0" offset="588" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 11264, Tag = 27" offset="600" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 1478" offset="612" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="622" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 32768, Tag = 0" offset="624" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 1024" offset="7560" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7570" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 0, Tag = 0" offset="7572" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 0" offset="7584" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 1025" offset="7596" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7606" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 33280, Tag = 0" offset="7608" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 4" offset="7620" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 1025" offset="7632" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7642" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 25088, Tag = 0" offset="7644" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 512, Tag = 3" offset="7656" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 768, Tag = 769" offset="7668" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7678" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 37376, Tag = 0" offset="7680" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 768, Tag = 30" offset="7692" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 769" offset="7704" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7714" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 19456, Tag = 0" offset="7716" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 1536, Tag = 136" offset="7728" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 769" offset="7740" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7750" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 19456, Tag = 0" offset="7752" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 5376, Tag = 136" offset="7764" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 769" offset="7776" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7786" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 768, Tag = 0" offset="7788" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 7168, Tag = 0" offset="7800" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 769" offset="7812" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7822" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 256, Tag = 0" offset="7824" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 16896, Tag = 0" offset="7836" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 1025" offset="7848" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7858" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 36864, Tag = 0" offset="7860" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 17152, Tag = 1" offset="7872" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 1025" offset="7884" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7894" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 49152, Tag = 0" offset="7896" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 17408, Tag = 1" offset="7908" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 1536, Tag = 1025" offset="7920" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7930" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 38912, Tag = 0" offset="7932" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 17664, Tag = 30" offset="7944" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 1536, Tag = 1025" offset="7956" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="7966" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 45056, Tag = 0" offset="7968" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 6400, Tag = 30" offset="7980" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 512, Tag = 966" offset="7992" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8002" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 256, Tag = 0" offset="8004" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 6656, Tag = 256" offset="8016" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 768, Tag = 1478" offset="8028" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8038" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 51200, Tag = 0" offset="8040" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 7424, Tag = 30" offset="8052" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 768, Tag = 966" offset="8064" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8074" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 57344, Tag = 0" offset="8076" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 7680, Tag = 30" offset="8088" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 512, Tag = 1478" offset="8100" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8110" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 58880, Tag = 0" offset="8112" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 7936, Tag = 30" offset="8124" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 512, Tag = 1478" offset="8136" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8146" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 62976, Tag = 0" offset="8148" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 8192, Tag = 30" offset="8160" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 512, Tag = 1478" offset="8172" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8182" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 1536, Tag = 0" offset="8184" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 12800, Tag = 31" offset="8196" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 1478" offset="8208" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8218" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 5632, Tag = 0" offset="8220" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 23552, Tag = 31" offset="8232" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 1478" offset="8244" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8254" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 7680, Tag = 0" offset="8256" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 16640, Tag = 31" offset="8268" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 1991" offset="8280" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8290" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 1 out of sequence</message>
      <message subMessage="Type = 9728, Tag = 1" offset="8292" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 24832, Tag = 31" offset="8304" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 1536, Tag = 3271" offset="8316" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8326" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 9728, Tag = 0" offset="8328" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 32" offset="8340" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8350" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 2048, Tag = 0" offset="8352" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 2048, Tag = 2048" offset="8364" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 54, Tag = 27136" offset="8376" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 224, Tag = 61952" offset="8388" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8398" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 40448 out of sequence</message>
      <message subMessage="Type = 389, Tag = 40448" offset="8400" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8410" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 30720 out of sequence</message>
      <message subMessage="Type = 579, Tag = 30720" offset="8412" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 743, Tag = 32768" offset="8424" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8434" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 18944 out of sequence</message>
      <message subMessage="Type = 904, Tag = 18944" offset="8436" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 170, Tag = 34816" offset="8448" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 164, Tag = 43776" offset="8460" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 189, Tag = 55552" offset="8472" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8482" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 2048 out of sequence</message>
      <message subMessage="Type = 164, Tag = 2048" offset="8484" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 160, Tag = 51712" offset="8496" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8506" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 35584 out of sequence</message>
      <message subMessage="Type = 215, Tag = 35584" offset="8508" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8518" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 0, Tag = 0" offset="8520" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8538" severity="info" id="TIFF-HUL-12" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-12">Unknown TIFF IFD tag: 0</message>
      <message subMessage="Type = 0, Tag = 0" offset="8544" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 0" offset="8568" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 0" offset="8580" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 0" offset="8592" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 0" offset="8604" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 0" offset="8616" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 0" offset="8628" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 0" offset="8640" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 33280, Tag = 0" offset="8652" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 4" offset="8664" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8674" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 25088, Tag = 0" offset="8676" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 3" offset="8688" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8698" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 256, Tag = 0" offset="8700" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 0" offset="8712" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 0" offset="8724" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 256, Tag = 0" offset="8736" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 0" offset="8748" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8766" severity="error" id="TIFF-HUL-4" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-4">Value offset not word-aligned: 3</message>
      <message subMessage="Type = 0, Tag = 0" offset="8772" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 68, Tag = 0" offset="8784" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 0" offset="8796" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 0" offset="8808" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 98, Tag = 768" offset="8820" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 130, Tag = 1024" offset="8832" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8842" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 0, Tag = 0" offset="8844" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 16131, Tag = 0" offset="8868" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 38129, Tag = 6040" offset="8880" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 16241, Tag = 34972" offset="8892" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8902" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 5457 out of sequence</message>
      <message subMessage="Type = 30822, Tag = 5457" offset="8904" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 163, Tag = 13297" offset="8916" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8926" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 0, Tag = 0" offset="8928" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 16128, Tag = 0" offset="8940" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 43835, Tag = 62400" offset="8952" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8962" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 20991 out of sequence</message>
      <message subMessage="Type = 60, Tag = 20991" offset="8964" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8974" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 264, Tag = 0" offset="8976" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 3" offset="8988" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="8998" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 0, Tag = 0" offset="9000" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 68, Tag = 0" offset="9012" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 0" offset="9024" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 0" offset="9036" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 98, Tag = 768" offset="9048" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 130, Tag = 1024" offset="9060" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9070" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message offset="9090" severity="error" id="TIFF-HUL-4" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-4">Value offset not word-aligned: 2229097383</message>
      <message subMessage="Type = 16371, Tag = 58677" offset="9096" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9106" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 32351 out of sequence</message>
      <message subMessage="Type = 60703, Tag = 32351" offset="9108" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9118" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 1148 out of sequence</message>
      <message subMessage="Type = 181, Tag = 1148" offset="9120" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9130" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 0, Tag = 0" offset="9132" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 16128, Tag = 0" offset="9144" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 44323, Tag = 16335" offset="9156" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9166" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 3233 out of sequence</message>
      <message subMessage="Type = 172, Tag = 3233" offset="9168" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9178" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 264, Tag = 0" offset="9180" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 3" offset="9192" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9202" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 0, Tag = 0" offset="9204" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 68, Tag = 0" offset="9216" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 0" offset="9228" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 0, Tag = 0" offset="9240" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 98, Tag = 768" offset="9252" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 130, Tag = 1024" offset="9264" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9274" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 16166, Tag = 56808" offset="9300" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9310" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 16975 out of sequence</message>
      <message subMessage="Type = 17659, Tag = 16975" offset="9312" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9322" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 3933 out of sequence</message>
      <message subMessage="Type = 135, Tag = 3933" offset="9324" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9334" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 0, Tag = 0" offset="9336" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 16128, Tag = 0" offset="9348" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 19829, Tag = 1215" offset="9360" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 23144, Tag = 21972" offset="9372" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 27903, Tag = 44383" offset="9384" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9394" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 20931 out of sequence</message>
      <message subMessage="Type = 63807, Tag = 20931" offset="9396" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9406" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 13889 out of sequence</message>
      <message subMessage="Type = 23001, Tag = 13889" offset="9408" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 47422, Tag = 53435" offset="9420" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9430" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 7858 out of sequence</message>
      <message subMessage="Type = 59398, Tag = 7858" offset="9432" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 19007, Tag = 20915" offset="9444" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 832, Tag = 65028" offset="9456" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9466" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 53444 out of sequence</message>
      <message subMessage="Type = 38206, Tag = 53444" offset="9468" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9478" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 50748 out of sequence</message>
      <message subMessage="Type = 15506, Tag = 50748" offset="9480" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9490" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 20944 out of sequence</message>
      <message subMessage="Type = 24383, Tag = 20944" offset="9492" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 10678, Tag = 36514" offset="9504" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 65342, Tag = 52986" offset="9516" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 219, Tag = 65496" offset="9528" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9538" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 132 out of sequence</message>
      <message subMessage="Type = 1030, Tag = 132" offset="9540" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 1029, Tag = 1028" offset="9552" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 1541, Tag = 1286" offset="9564" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 1541, Tag = 1545" offset="9576" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 1544, Tag = 2825" offset="9588" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9598" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 2054 out of sequence</message>
      <message subMessage="Type = 3083, Tag = 2054" offset="9600" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 2571, Tag = 2570" offset="9612" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3088, Tag = 3082" offset="9624" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9636" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 4108" offset="9648" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9658" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 3084 out of sequence</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9660" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9672" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9684" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9696" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9708" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9720" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 1793, Tag = 3084" offset="9732" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9742" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 1799 out of sequence</message>
      <message subMessage="Type = 3085, Tag = 1799" offset="9744" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 4112, Tag = 6157" offset="9756" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9766" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 5144 out of sequence</message>
      <message subMessage="Type = 3598, Tag = 5144" offset="9768" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9778" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 5134 out of sequence</message>
      <message subMessage="Type = 3604, Tag = 5134" offset="9780" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9790" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 3598 out of sequence</message>
      <message subMessage="Type = 5134, Tag = 3598" offset="9792" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9802" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 3089 out of sequence</message>
      <message subMessage="Type = 3084, Tag = 3089" offset="9804" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9814" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 3084 out of sequence</message>
      <message subMessage="Type = 4369, Tag = 3084" offset="9816" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9828" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3089, Tag = 3084" offset="9840" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9852" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9864" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9876" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9888" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9900" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 3084, Tag = 3084" offset="9912" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 65292, Tag = 3084" offset="9924" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9934" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 221 out of sequence</message>
      <message subMessage="Type = 25600, Tag = 25954" offset="9948" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9958" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 192 out of sequence</message>
      <message subMessage="Type = 0, Tag = 192" offset="9960" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 192, Tag = 65281" offset="9972" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9982" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 2065 out of sequence</message>
      <message subMessage="Type = 49152, Tag = 2065" offset="9984" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="9994" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 1 out of sequence</message>
      <message offset="10002" severity="error" id="TIFF-HUL-4" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-4">Value offset not word-aligned: 17891841</message>
      <message subMessage="Type = 41473, Tag = 50431" offset="10008" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="10018" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 1792, Tag = 0" offset="10020" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 257, Tag = 257" offset="10032" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="10042" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 1 out of sequence</message>
      <message subMessage="Type = 0, Tag = 1" offset="10044" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="10054" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 0 out of sequence</message>
      <message subMessage="Type = 0, Tag = 0" offset="10056" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message subMessage="Type = 773, Tag = 1024" offset="10068" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="10086" severity="error" id="TIFF-HUL-4" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-4">Value offset not word-aligned: 33554699</message>
      <message offset="10090" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 770 out of sequence</message>
      <message subMessage="Type = 257, Tag = 770" offset="10092" severity="error" id="TIFF-HUL-3" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-3">Unknown data type</message>
      <message offset="10102" severity="error" id="TIFF-HUL-2" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-2">Tag 257 out of sequence</message>
      <message offset="65536" severity="info" id="TIFF-HUL-12" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-12">Unknown TIFF IFD tag: 0</message>
      <message offset="16842496" severity="info" id="TIFF-HUL-12" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-12">Unknown TIFF IFD tag: 0</message>
      <message offset="17891841" severity="info" id="TIFF-HUL-12" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-12">Unknown TIFF IFD tag: 1</message>
      <message offset="33554699" severity="info" id="TIFF-HUL-12" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-12">Unknown TIFF IFD tag: 1538</message>
      <message offset="1868841230" severity="info" id="TIFF-HUL-12" infoLink="https://github.com/openpreserve/jhove/wiki/TIFF-hul-Messages#tiff-hul-12">Unknown TIFF IFD tag: 221</message>
     </messages>
     <mimeType>image/tiff</mimeType>
    </repInfo>
   </jhove>
   [Fatal Error] :1:22: Content is not allowed in prolog.



----

.. _JHOVE-1.32.1-file-scraper/e9cd0c98-bbc4-4a5d-b17d-6d073775a95c:

:ref:`file-scraper/e9cd0c98-bbc4-4a5d-b17d-6d073775a95c`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:50:39+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/text_html/invalid_4.01_illegal_tags.html">
     <reportingModule release="1.4.4" date="2024-08-22">HTML-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>212</size>
     <format>HTML</format>
     <version>HTML 4.01</version>
     <status>Well-Formed, but not valid</status>
     <messages>
      <message subMessage="Name = paragraafi, Line = 10, Column = 2" severity="error" id="HTML-HUL-6" infoLink="https://github.com/openpreserve/jhove/wiki/HTML-hul-Messages#html-hul-6">Unknown tag</message>
     </messages>
     <mimeType>text/html</mimeType>
     <profiles>
      <profile>Strict</profile>
     </profiles>
     <properties>
      <property>
       <name>HTMLMetadata</name>
       <values arity="List" type="Property">
       <property>
        <name>Title</name>
        <values arity="Scalar" type="String">
         <value>Otsikko
   </value>
        </values>
       </property>
       </values>
      </property>
     </properties>
    </repInfo>
   </jhove>
   Found encoding declaration (:unav) from the file /corpus/file-scraper/tests/data/text_html/invalid_4.01_illegal_tags.html, but UTF-8 was expected.
   MIME type (:unav) with version (:unav) is not supported.



----

.. _JHOVE-1.32.1-file-scraper/65e97681-3a6c-4416-b4ff-b501a4f8a06b:

:ref:`file-scraper/65e97681-3a6c-4416-b4ff-b501a4f8a06b`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:50:41+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/text_html/invalid_4.01_nodoctype.html">
     <reportingModule release="1.4.4" date="2024-08-22">HTML-hul</reportingModule>
     <lastModified>2025-11-21T13:58:37+02:00</lastModified>
     <size>91</size>
     <format>HTML</format>
     <status>Well-Formed, but not valid</status>
     <messages>
      <message severity="error" id="HTML-HUL-16" infoLink="https://github.com/openpreserve/jhove/wiki/HTML-hul-Messages#html-hul-16">Unrecognized or missing DOCTYPE declaration; validation continuing as HTML 3.2</message>
      <message severity="info" id="HTML-HUL-22" infoLink="https://github.com/openpreserve/jhove/wiki/HTML-hul-Messages#html-hul-22">This HTML version is currently not supported, falling back to HTML 3.2</message>
     </messages>
     <mimeType>text/html</mimeType>
     <properties>
      <property>
       <name>HTMLMetadata</name>
       <values arity="List" type="Property">
       <property>
        <name>Title</name>
        <values arity="Scalar" type="String">
         <value>Otsikko
   </value>
        </values>
       </property>
       </values>
      </property>
     </properties>
    </repInfo>
   </jhove>
   Found encoding declaration (:unav) from the file /corpus/file-scraper/tests/data/text_html/invalid_4.01_nodoctype.html, but UTF-8 was expected.
   MIME type (:unav) with version (:unav) is not supported.



----

.. _JHOVE-1.32.1-file-scraper/fa318d1f-0d26-40a3-b35c-16b979943a72:

:ref:`file-scraper/fa318d1f-0d26-40a3-b35c-16b979943a72`
........................................................


**Validator output:**


.. code::


   Validator returned error.
   <?xml version="1.0" encoding="UTF-8"?>
   <jhove xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns="http://schema.openpreservation.org/ois/xml/ns/jhove" xsi:schemaLocation="http://schema.openpreservation.org/ois/xml/ns/jhove https://schema.openpreservation.org/ois/xml/xsd/jhove/1.9/jhove.xsd" name="Jhove" release="1.32.1" date="2025-02-06">
    <date>2026-12-08T12:50:50+02:00</date>
    <repInfo uri="/corpus/file-scraper/tests/data/text_html/invalid_5_nodoctype.html">
     <reportingModule release="1.4.4" date="2024-08-22">HTML-hul</reportingModule>
     <lastModified>2026-06-26T14:40:53+03:00</lastModified>
     <size>114</size>
     <format>HTML</format>
     <status>Well-Formed, but not valid</status>
     <messages>
      <message severity="error" id="HTML-HUL-16" infoLink="https://github.com/openpreserve/jhove/wiki/HTML-hul-Messages#html-hul-16">Unrecognized or missing DOCTYPE declaration; validation continuing as HTML 3.2</message>
      <message severity="info" id="HTML-HUL-22" infoLink="https://github.com/openpreserve/jhove/wiki/HTML-hul-Messages#html-hul-22">This HTML version is currently not supported, falling back to HTML 3.2</message>
     </messages>
     <mimeType>text/html</mimeType>
     <properties>
      <property>
       <name>HTMLMetadata</name>
       <values arity="List" type="Property">
       <property>
        <name>Title</name>
        <values arity="Scalar" type="String">
         <value>Otsikko</value>
        </values>
       </property>
       </values>
      </property>
     </properties>
    </repInfo>
   </jhove>
   Found encoding declaration (:unav) from the file /corpus/file-scraper/tests/data/text_html/invalid_5_nodoctype.html, but UTF-8 was expected.
   MIME type (:unav) with version (:unav) is not supported.



----

.. _JHOVE-1.32.1-corpus/file/da4ba779-78ea-4f45-9d79-8e1a44f4b197:

:ref:`corpus/file/da4ba779-78ea-4f45-9d79-8e1a44f4b197`
.......................................................


**Validator output:**


.. code::


   Validator returned error.

Long output removed. Check manually.

----

.. _jpylyzer 2.2.1:

jpylyzer 2.2.1
--------------


.. contents:: Files:
   :local:
   :depth: 1


.. _jpylyzer-2.2.1-corpus/file/8c8159e9-97ac-48ae-a649-523425165481:

:ref:`corpus/file/8c8159e9-97ac-48ae-a649-523425165481`
.......................................................


**Validator output:**


.. code::


   Failed: document is not well-formed.
   <file><fileInfo><fileName>invalid__data_missing.jp2</fileName><filePath>/corpus/file-scraper/tests/data/image_jp2/invalid__data_missing.jp2</filePath><fileSizeInBytes>546</fileSizeInBytes><fileLastModified>2026-06-26T14:40:53.732169</fileLastModified></fileInfo><statusInfo><success>True</success></statusInfo><isValid format="jp2">False</isValid><tests><containsFileTypeBox>False</containsFileTypeBox><containsJP2HeaderBox>False</containsJP2HeaderBox><containsContiguousCodestreamBox>False</containsContiguousCodestreamBox><secondBoxIsFileTypeBox>False</secondBoxIsFileTypeBox><locationJP2HeaderBoxIsValid>False</locationJP2HeaderBoxIsValid></tests><properties><signatureBox /><unknownBox><boxType>typj</boxType></unknownBox></properties><warnings><unknownBox><warning>ignoring unknown box 'typj'</warning></unknownBox></warnings></file>



----

.. _jpylyzer-2.2.1-file-scraper/1d48d922-47b3-4edf-a383-b0d86c3ebd84:

:ref:`file-scraper/1d48d922-47b3-4edf-a383-b0d86c3ebd84`
........................................................


**Validator output:**


.. code::


   Failed: document is not well-formed.
   <file><fileInfo><fileName>invalid__header_box_missing_bytes.jp2</fileName><filePath>/corpus/file-scraper/tests/data/image_jp2/invalid__header_box_missing_bytes.jp2</filePath><fileSizeInBytes>546</fileSizeInBytes><fileLastModified>2026-06-26T14:40:53.732169</fileLastModified></fileInfo><statusInfo><success>True</success></statusInfo><isValid format="jp2">False</isValid><tests><jp2HeaderBox><containsImageHeaderBox>False</containsImageHeaderBox><containsColourSpecificationBox>False</containsColourSpecificationBox><firstJP2HeaderBoxIsImageHeaderBox>False</firstJP2HeaderBoxIsImageHeaderBox></jp2HeaderBox><containsContiguousCodestreamBox>False</containsContiguousCodestreamBox><locationJP2HeaderBoxIsValid>False</locationJP2HeaderBoxIsValid></tests><properties><signatureBox /><fileTypeBox><br>jp2 </br><minV>0</minV><cL>jp2 </cL></fileTypeBox><jp2HeaderBox><unknownBox><boxType>hdr</boxType></unknownBox></jp2HeaderBox><unknownBox><boxType /></unknownBox><unknownBox><boxType>\@</boxType></unknownBox></properties><warnings><jp2HeaderBox><unknownBox><warning>ignoring unknown box 'hdr'</warning></unknownBox></jp2HeaderBox><unknownBox><warning>ignoring unknown box ''</warning></unknownBox><unknownBox><warning>ignoring unknown box '\@'</warning></unknownBox></warnings></file>



----

.. _libmagic 5.39:

libmagic 5.39
-------------


.. contents:: Files:
   :local:
   :depth: 1


.. _libmagic-5.39-file-scraper/6bba2836-c52f-474e-851e-2b2c10090a02:

:ref:`file-scraper/6bba2836-c52f-474e-851e-2b2c10090a02`
........................................................


**Validator output:**


.. code::


   MIME type application/pdf with version 1.0 is not supported.



----

.. _libmagic-5.39-file-scraper/4c56c763-9ddc-4dfe-b332-081f001e1ba2:

:ref:`file-scraper/4c56c763-9ddc-4dfe-b332-081f001e1ba2`
........................................................


**Validator output:**


.. code::


   MIME type application/pdf with version 1.0 is not supported.



----

.. _libmagic-5.39-file-scraper/fd6c78df-033c-4219-95d9-bbae3e81923c:

:ref:`file-scraper/fd6c78df-033c-4219-95d9-bbae3e81923c`
........................................................


**Validator output:**


.. code::


   MIME type application/pdf with version 1.1 is not supported.



----

.. _libmagic-5.39-file-scraper/a0a4209a-239f-4cc7-9dd9-1f3f9b6bf624:

:ref:`file-scraper/a0a4209a-239f-4cc7-9dd9-1f3f9b6bf624`
........................................................


**Validator output:**


.. code::


   MIME type application/pdf with version 1.1 is not supported.



----

.. _libmagic-5.39-file-scraper/8380bd21-7ffb-4588-91f4-5eee469ee826:

:ref:`file-scraper/8380bd21-7ffb-4588-91f4-5eee469ee826`
........................................................


**Validator output:**


.. code::


   MIME type application/pdf with version 1.1 is not supported.



----

.. _libmagic-5.39-file-scraper/b22c925e-7e20-42f0-a2bb-04cdc0c10388:

:ref:`file-scraper/b22c925e-7e20-42f0-a2bb-04cdc0c10388`
........................................................


**Validator output:**


.. code::


   MIME type application/pdf with version 1.0 is not supported.



----

.. _libmagic-5.39-file-scraper/605fba04-371d-4de8-a1cc-a07bd4c80660:

:ref:`file-scraper/605fba04-371d-4de8-a1cc-a07bd4c80660`
........................................................


**Validator output:**


.. code::


   MIME type application/pdf with version 1.8 is not supported.



----

.. _libmagic-5.39-file-scraper/467e9ad2-a091-4af1-b364-fee4ce6fa320:

:ref:`file-scraper/467e9ad2-a091-4af1-b364-fee4ce6fa320`
........................................................


**Validator output:**


.. code::


   MIME type application/pdf with version 1.8 is not supported.



----

.. _libmagic-5.39-corpus/file/8fbb8c2c-8c86-40ea-9343-cebe426e6309:

:ref:`corpus/file/8fbb8c2c-8c86-40ea-9343-cebe426e6309`
.......................................................


**Validator output:**


.. code::


   MIME type image/gif with version GIF image data 10 x 6 is not supported.



----

.. _libmagic-5.39-corpus/file/b2c7ca67-2919-46d7-8d3c-86926605ef80:

:ref:`corpus/file/b2c7ca67-2919-46d7-8d3c-86926605ef80`
.......................................................


**Validator output:**


.. code::


   MIME type image/gif with version GIF image data 10 x 6 is not supported.



----

.. _libreoffice 24.8.2.1:

libreoffice 24.8.2.1
--------------------


.. contents:: Files:
   :local:
   :depth: 1


.. _libreoffice-24.8.2.1-file-scraper/ca422367-f71a-46d0-8c76-1bd482a83c6c:

:ref:`file-scraper/ca422367-f71a-46d0-8c76-1bd482a83c6c`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/ff358d30-fbca-49cf-93ef-95952f31b9ad:

:ref:`file-scraper/ff358d30-fbca-49cf-93ef-95952f31b9ad`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-corpus/file/01b29796-ff3b-48d3-9413-7c3552545fe1:

:ref:`corpus/file/01b29796-ff3b-48d3-9413-7c3552545fe1`
.......................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/99c2076d-881c-43c5-81fa-e7bbd3865e23:

:ref:`file-scraper/99c2076d-881c-43c5-81fa-e7bbd3865e23`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/74481af9-f119-4383-967d-432f8093a28e:

:ref:`file-scraper/74481af9-f119-4383-967d-432f8093a28e`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-corpus/file/4cf96a59-7581-44a5-af2c-1004a9507f81:

:ref:`corpus/file/4cf96a59-7581-44a5-af2c-1004a9507f81`
.......................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/5dab279b-f3f7-43c3-92b9-69240d34bb6c:

:ref:`file-scraper/5dab279b-f3f7-43c3-92b9-69240d34bb6c`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/1396afe9-02b3-4309-bc0a-d2f9f855541e:

:ref:`file-scraper/1396afe9-02b3-4309-bc0a-d2f9f855541e`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-corpus/file/8cfacd38-1ffc-43a3-a417-4aacb948d4ef:

:ref:`corpus/file/8cfacd38-1ffc-43a3-a417-4aacb948d4ef`
.......................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/ac9f4527-0c82-4235-94a8-6f0d13101787:

:ref:`file-scraper/ac9f4527-0c82-4235-94a8-6f0d13101787`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/78f374a4-44d1-42fc-9fd0-6d7763e93f1b:

:ref:`file-scraper/78f374a4-44d1-42fc-9fd0-6d7763e93f1b`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-corpus/file/0abe73ff-c64a-404f-a778-03943ad1e275:

:ref:`corpus/file/0abe73ff-c64a-404f-a778-03943ad1e275`
.......................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/1b06efde-2ed9-4dd6-9a4c-78369e462bb8:

:ref:`file-scraper/1b06efde-2ed9-4dd6-9a4c-78369e462bb8`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/d6307547-1ef8-43e0-baf0-5dbc48a28895:

:ref:`file-scraper/d6307547-1ef8-43e0-baf0-5dbc48a28895`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-corpus/file/81396d5f-f4f4-4ef2-b36d-0d5cefac9a01:

:ref:`corpus/file/81396d5f-f4f4-4ef2-b36d-0d5cefac9a01`
.......................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/a4a14ec2-d97a-4e43-ad64-ec5d5a6922fc:

:ref:`file-scraper/a4a14ec2-d97a-4e43-ad64-ec5d5a6922fc`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/cc8dcebe-201c-43f0-9f99-84217ad8eeb6:

:ref:`file-scraper/cc8dcebe-201c-43f0-9f99-84217ad8eeb6`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _libreoffice-24.8.2.1-file-scraper/f322aabc-246a-489b-b0c5-d7aab811b8b9:

:ref:`file-scraper/f322aabc-246a-489b-b0c5-d7aab811b8b9`
........................................................


**Validator output:**


.. code::


   Error: source file could not be loaded



----

.. _lxml 4.6.5.0:

lxml 4.6.5.0
------------


.. contents:: Files:
   :local:
   :depth: 1


.. _lxml-4.6.5.0-corpus/file/489a6094-91f4-4bc8-8f68-9b8c375560e2:

:ref:`corpus/file/489a6094-91f4-4bc8-8f68-9b8c375560e2`
.......................................................


**Validator output:**


.. code::


   Corrupted ZIP archive



----

.. _lxml-4.6.5.0-corpus/file/560f4006-ef62-47a5-9862-9a390c435b6b:

:ref:`corpus/file/560f4006-ef62-47a5-9862-9a390c435b6b`
.......................................................


**Validator output:**


.. code::


   Corrupted ZIP archive



----

.. _lxml-4.6.5.0-corpus/file/a91f3402-337e-46cd-b542-9dc5eefc3fe2:

:ref:`corpus/file/a91f3402-337e-46cd-b542-9dc5eefc3fe2`
.......................................................


**Validator output:**


.. code::


   Corrupted ZIP archive



----

.. _lxml-4.6.5.0-corpus/file/70487cd5-d9d3-4934-aa54-3954b555c866:

:ref:`corpus/file/70487cd5-d9d3-4934-aa54-3954b555c866`
.......................................................


**Validator output:**


.. code::


   Corrupted ZIP archive



----

.. _lxml-4.6.5.0-corpus/file/703c816d-f54a-4d61-a42e-f7864f737ac3:

:ref:`corpus/file/703c816d-f54a-4d61-a42e-f7864f737ac3`
.......................................................


**Validator output:**


.. code::


   Corrupted ZIP archive



----

.. _lxml-4.6.5.0-corpus/file/acae6498-c72e-461c-a09c-631ee0e9d2f5:

:ref:`corpus/file/acae6498-c72e-461c-a09c-631ee0e9d2f5`
.......................................................


**Validator output:**


.. code::


   Corrupted ZIP archive



----

.. _lxml-4.6.5.0-corpus/file/847ff599-02b8-4b5e-acad-dbd19d6be508:

:ref:`corpus/file/847ff599-02b8-4b5e-acad-dbd19d6be508`
.......................................................


**Validator output:**


.. code::


   Corrupted ZIP archive



----

.. _lxml-4.6.5.0-corpus/file/85c450c4-4983-4143-9057-a1b1c30c08c4:

:ref:`corpus/file/85c450c4-4983-4143-9057-a1b1c30c08c4`
.......................................................


**Validator output:**


.. code::


   Corrupted ZIP archive



----

.. _lxml-4.6.5.0-file-scraper/23d70128-b0f7-443e-b628-a4417d04636d:

:ref:`file-scraper/23d70128-b0f7-443e-b628-a4417d04636d`
........................................................


**Validator output:**


.. code::


   The meta.xml of ODF file is invalid



----

.. _lxml-4.6.5.0-corpus/file/7493c970-dcf6-4f79-9aa5-e50976798669:

:ref:`corpus/file/7493c970-dcf6-4f79-9aa5-e50976798669`
.......................................................


**Validator output:**


.. code::


   Corrupted ZIP archive



----

.. _lxml-4.6.5.0-corpus/file/de76b410-cbf9-42cc-9c15-f185c380eab6:

:ref:`corpus/file/de76b410-cbf9-42cc-9c15-f185c380eab6`
.......................................................


**Validator output:**


.. code::


   Corrupted ZIP archive



----

.. _lxml-4.6.5.0-file-scraper/d4df5045-85ab-4476-810d-71e883cc2673:

:ref:`file-scraper/d4df5045-85ab-4476-810d-71e883cc2673`
........................................................


**Validator output:**


.. code::


   /corpus/file-scraper/tests/data/text_xml/invalid_1.0_addml.xml:6: element descriptionss: Schemas validity error : Element '{http://www.arkivverket.no/standarder/addml}descriptionss': This element is not expected. Expected is one of ( {http://www.arkivverket.no/standarder/addml}description, {http://www.arkivverket.no/standarder/addml}reference, {http://www.arkivverket.no/standarder/addml}flatFiles, {http://www.arkivverket.no/standarder/addml}dataObjects ).
   /corpus/file-scraper/tests/data/text_xml/invalid_1.0_addml.xml fails to validate
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-file-scraper/84eb4623-b43b-4c53-9c40-fa9d942d2484:

:ref:`file-scraper/84eb4623-b43b-4c53-9c40-fa9d942d2484`
........................................................


**Validator output:**


.. code::


   warning: failed to load external entity "http://localhost/loucalll.xsd"
   /tmp/file-scraper-a95vzrxs.tmp:2: element import: Schemas parser warning : Element '{http://www.w3.org/2001/XMLSchema}import': Failed to locate a schema at location 'http://localhost/loucalll.xsd'. Skipping the import.
   /corpus/file-scraper/tests/data/text_xml/invalid_1.0_catalog.xml:3: element note: Schemas validity error : Element '{http://localhost/}note': No matching global declaration available for the validation root.
   /corpus/file-scraper/tests/data/text_xml/invalid_1.0_catalog.xml fails to validate
   Extractor didn't produce any output streams.
   Schema definition probably missing from XML catalog



----

.. _lxml-4.6.5.0-file-scraper/a818c599-222f-412f-be9b-5381b8adac65:

:ref:`file-scraper/a818c599-222f-412f-be9b-5381b8adac65`
........................................................


**Validator output:**


.. code::


   /corpus/file-scraper/tests/data/text_xml/invalid_1.0_diacritics_in_schema_path.xml:3: element note: Schemas validity error : Element '{http://localhost/}note': No matching global declaration available for the validation root.
   /corpus/file-scraper/tests/data/text_xml/invalid_1.0_diacritics_in_schema_path.xml fails to validate
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-file-scraper/55596b35-c3d9-447c-ac9d-25df3f6dda30:

:ref:`file-scraper/55596b35-c3d9-447c-ac9d-25df3f6dda30`
........................................................


**Validator output:**


.. code::


   /corpus/file-scraper/tests/data/text_xml/invalid_1.0_dtd.xml:8: element note: validity error : Element note content does not follow the DTD, expecting (name , date , heading , body), got (name date heading )
   </note>
          ^
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-corpus/file/69c53d19-2171-4817-a17a-060ef1577c7e:

:ref:`corpus/file/69c53d19-2171-4817-a17a-060ef1577c7e`
.......................................................


**Validator output:**


.. code::


   Failed: document is not well-formed.
   Premature end of data in tag name line 3, line 3, column 20 (invalid_1.0_incorrect_encoding_ascii.xml, line 3)
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-file-scraper/0a7c133f-07fe-4d8b-b162-c90513ffaec3:

:ref:`file-scraper/0a7c133f-07fe-4d8b-b162-c90513ffaec3`
........................................................


**Validator output:**


.. code::


   Failed: document is not well-formed.
   Input is not proper UTF-8, indicate encoding !
   Bytes: 0xC4 0x3C 0x2F 0x6E, line 3, column 20 (invalid_1.0_incorrect_encoding.xml, line 3)
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-file-scraper/0a7c133f-07fe-4d8b-b162-c90513ffaec3:

:ref:`file-scraper/0a7c133f-07fe-4d8b-b162-c90513ffaec3`
........................................................


**Validator output:**


.. code::


   Failed: document is not well-formed.
   Input is not proper UTF-8, indicate encoding !
   Bytes: 0xC4 0x3C 0x2F 0x6E, line 3, column 20 (invalid_1.0_incorrect_encoding.xml, line 3)
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-file-scraper/566f91ce-9e55-4cc8-83d7-7d8cad3077ba:

:ref:`file-scraper/566f91ce-9e55-4cc8-83d7-7d8cad3077ba`
........................................................


**Validator output:**


.. code::


   warning: failed to load external entity "/tmp/loucalll.xsd"
   /tmp/file-scraper-d184xun7.tmp:2: element import: Schemas parser warning : Element '{http://www.w3.org/2001/XMLSchema}import': Failed to locate a schema at location '/tmp/loucalll.xsd'. Skipping the import.
   /corpus/file-scraper/tests/data/text_xml/invalid_1.0_local_xsd.xml:3: element note: Schemas validity error : Element '{http://localhost/}note': No matching global declaration available for the validation root.
   /corpus/file-scraper/tests/data/text_xml/invalid_1.0_local_xsd.xml fails to validate
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-file-scraper/8f694f62-c3a5-426e-8913-f98985306fc6:

:ref:`file-scraper/8f694f62-c3a5-426e-8913-f98985306fc6`
........................................................


**Validator output:**


.. code::


   Failed: document is not well-formed.
   Opening and ending tag mismatch: body line 6 and note, line 7, column 8 (invalid_1.0_no_closing_tag.xml, line 7)
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-file-scraper/ff8c8ec1-9468-44da-bf85-3ac9b6580b72:

:ref:`file-scraper/ff8c8ec1-9468-44da-bf85-3ac9b6580b72`
........................................................


**Validator output:**


.. code::


   /corpus/file-scraper/tests/data/text_xml/invalid_1.0_no_namespace_xsd.xml:3: element beginnersbook: Schemas validity error : Element 'beginnersbook': Missing child element(s). Expected is ( message ).
   /corpus/file-scraper/tests/data/text_xml/invalid_1.0_no_namespace_xsd.xml fails to validate
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-corpus/file/45f588ed-07f9-40f8-b3bb-632ea2758897:

:ref:`corpus/file/45f588ed-07f9-40f8-b3bb-632ea2758897`
.......................................................


**Validator output:**


.. code::


   Found encoding declaration US-ASCII from the file /corpus/file-scraper/tests/data/text_xml/invalid_1.0_unknown_encoding.xml, which is not compatible with UNKNOWN-8BIT



----

.. _lxml-4.6.5.0-corpus/file/45f588ed-07f9-40f8-b3bb-632ea2758897:

:ref:`corpus/file/45f588ed-07f9-40f8-b3bb-632ea2758897`
.......................................................


**Validator output:**


.. code::


   Failed: document is not well-formed.
   Premature end of data in tag body line 6, line 6, column 9 (invalid_1.0_unknown_encoding.xml, line 6)
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-file-scraper/1b8d91f5-3c34-4cc7-87db-416748ad6d38:

:ref:`file-scraper/1b8d91f5-3c34-4cc7-87db-416748ad6d38`
........................................................


**Validator output:**


.. code::


   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:2: namespace error : Namespace prefix xsd on schema is not defined
   <xsd:schema elementFormDefault="qualified" attributeFormDefault="unqualified">
                                                                                ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:4: namespace error : Namespace prefix xsd on element is not defined
       <xsd:element name="note" type="noteType"/>
                                               ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:6: namespace error : Namespace prefix xsd on complexType is not defined
       <xsd:complexType name="noteType">
                                       ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:7: namespace error : Namespace prefix xsd on sequence is not defined
           <xsd:sequence>
                        ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:8: namespace error : Namespace prefix xsd on element is not defined
               <xsd:element name="name" type="xsd:string"/>
                                                         ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:9: namespace error : Namespace prefix xsd on element is not defined
               <xsd:element name="date" type="xsd:string"/>
                                                         ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:10: namespace error : Namespace prefix xsd on element is not defined
               <xsd:element name="heading" type="xsd:string"/>
                                                            ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:11: namespace error : Namespace prefix xsd on element is not defined
               <xsd:element name="body" type="xsd:string"/>
                                                         ^
   /tmp/file-scraper-mxw0qp2w.tmp:2: element import: Schemas parser error : Element '{http://www.w3.org/2001/XMLSchema}import': The XML document '/corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd' is not a schema document.
   WXS schema /tmp/file-scraper-mxw0qp2w.tmp failed to compile
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-file-scraper/5563b5fe-a58e-42b2-906a-cee18aa5c955:

:ref:`file-scraper/5563b5fe-a58e-42b2-906a-cee18aa5c955`
........................................................


**Validator output:**


.. code::


   Failed: document is not well-formed.
   error parsing attribute name, line 9, column 9 (invalid_local.xsd, line 9)
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-file-scraper/fa95392b-5965-4ee2-a76c-23c730d49ae8:

:ref:`file-scraper/fa95392b-5965-4ee2-a76c-23c730d49ae8`
........................................................


**Validator output:**


.. code::


   warning: failed to load external entity "http://localhost/loucalll.xsd"
   /tmp/file-scraper-dg9bo5xz.tmp:2: element import: Schemas parser warning : Element '{http://www.w3.org/2001/XMLSchema}import': Failed to locate a schema at location 'http://localhost/loucalll.xsd'. Skipping the import.
   /corpus/file-scraper/tests/data/text_xml/valid_1.0_catalog.xml:3: element note: Schemas validity error : Element '{http://localhost/}note': No matching global declaration available for the validation root.
   /corpus/file-scraper/tests/data/text_xml/valid_1.0_catalog.xml fails to validate
   Extractor didn't produce any output streams.
   Schema definition probably missing from XML catalog



----

.. _lxml-4.6.5.0-file-scraper/5e9d7734-ce84-48cd-97c7-89d28dfdc00c:

:ref:`file-scraper/5e9d7734-ce84-48cd-97c7-89d28dfdc00c`
........................................................


**Validator output:**


.. code::


   warning: failed to load external entity "/tmp/loucalll.xsd"
   /tmp/file-scraper-l38atyhl.tmp:2: element import: Schemas parser warning : Element '{http://www.w3.org/2001/XMLSchema}import': Failed to locate a schema at location '/tmp/loucalll.xsd'. Skipping the import.
   /corpus/file-scraper/tests/data/text_xml/valid_1.0_local_xsd.xml:3: element note: Schemas validity error : Element '{http://localhost/}note': No matching global declaration available for the validation root.
   /corpus/file-scraper/tests/data/text_xml/valid_1.0_local_xsd.xml fails to validate
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-file-scraper/22497350-66fb-48e7-a74a-f17591ef8055:

:ref:`file-scraper/22497350-66fb-48e7-a74a-f17591ef8055`
........................................................


**Validator output:**


.. code::


   warning: failed to load external entity "http://localhost/loucalll.xsd"
   /tmp/file-scraper-17lwtir3.tmp:2: element import: Schemas parser warning : Element '{http://www.w3.org/2001/XMLSchema}import': Failed to locate a schema at location 'http://localhost/loucalll.xsd'. Skipping the import.
   /corpus/file-scraper/tests/data/text_xml/valid_1.0_no_namespace_catalog.xml:3: element beginnersbook: Schemas validity error : Element 'beginnersbook': No matching global declaration available for the validation root.
   /corpus/file-scraper/tests/data/text_xml/valid_1.0_no_namespace_catalog.xml fails to validate
   Extractor didn't produce any output streams.
   Schema definition probably missing from XML catalog



----

.. _lxml-4.6.5.0-file-scraper/aa0d17fe-3d6e-49d6-94d0-f82f0b0243ab:

:ref:`file-scraper/aa0d17fe-3d6e-49d6-94d0-f82f0b0243ab`
........................................................


**Validator output:**


.. code::


   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:2: namespace error : Namespace prefix xsd on schema is not defined
   <xsd:schema elementFormDefault="qualified" attributeFormDefault="unqualified">
                                                                                ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:4: namespace error : Namespace prefix xsd on element is not defined
       <xsd:element name="note" type="noteType"/>
                                               ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:6: namespace error : Namespace prefix xsd on complexType is not defined
       <xsd:complexType name="noteType">
                                       ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:7: namespace error : Namespace prefix xsd on sequence is not defined
           <xsd:sequence>
                        ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:8: namespace error : Namespace prefix xsd on element is not defined
               <xsd:element name="name" type="xsd:string"/>
                                                         ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:9: namespace error : Namespace prefix xsd on element is not defined
               <xsd:element name="date" type="xsd:string"/>
                                                         ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:10: namespace error : Namespace prefix xsd on element is not defined
               <xsd:element name="heading" type="xsd:string"/>
                                                            ^
   /corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd:11: namespace error : Namespace prefix xsd on element is not defined
               <xsd:element name="body" type="xsd:string"/>
                                                         ^
   /tmp/file-scraper-p6obb_k0.tmp:2: element import: Schemas parser error : Element '{http://www.w3.org/2001/XMLSchema}import': The XML document '/corpus/file-scraper/tests/data/text_xml/supplementary/local_nons.xsd' is not a schema document.
   WXS schema /tmp/file-scraper-p6obb_k0.tmp failed to compile
   Extractor didn't produce any output streams.



----

.. _lxml-4.6.5.0-corpus/file/958d9235-0532-4cfa-b929-6378b572f285:

:ref:`corpus/file/958d9235-0532-4cfa-b929-6378b572f285`
.......................................................


**Validator output:**


.. code::


   Failed: document is not well-formed.
   Namespace prefix xsd on schema is not defined, line 2, column 78 (local_nons.xsd, line 2)
   Extractor didn't produce any output streams.



----

.. _Pillow 11.3.0:

Pillow 11.3.0
-------------


.. contents:: Files:
   :local:
   :depth: 1


.. _Pillow-11.3.0-corpus/file/8fbb8c2c-8c86-40ea-9343-cebe426e6309:

:ref:`corpus/file/8fbb8c2c-8c86-40ea-9343-cebe426e6309`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file.
   cannot identify image file '/corpus/file-scraper/tests/data/image_gif/invalid_1987a_broken_header.gif'
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-corpus/file/79f4b2b7-9eac-4352-a188-91c1e50ceeab:

:ref:`corpus/file/79f4b2b7-9eac-4352-a188-91c1e50ceeab`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file.
   Image size (2662166000 pixels) exceeds limit of 715827882 pixels, could be decompression bomb DOS attack.
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-corpus/file/b2c7ca67-2919-46d7-8d3c-86926605ef80:

:ref:`corpus/file/b2c7ca67-2919-46d7-8d3c-86926605ef80`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file.
   cannot identify image file '/corpus/file-scraper/tests/data/image_gif/invalid_1989a_broken_header.gif'
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-corpus/file/866f401f-f48d-4c94-802c-39a56bfa6017:

:ref:`corpus/file/866f401f-f48d-4c94-802c-39a56bfa6017`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file.
   cannot identify image file '/corpus/file-scraper/tests/data/image_gif/invalid_1989a_truncated.gif'
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-corpus/file/8c8159e9-97ac-48ae-a649-523425165481:

:ref:`corpus/file/8c8159e9-97ac-48ae-a649-523425165481`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file.
   Expected to read 8 bytes but only got 0.
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-file-scraper/1d48d922-47b3-4edf-a383-b0d86c3ebd84:

:ref:`file-scraper/1d48d922-47b3-4edf-a383-b0d86c3ebd84`
........................................................


**Validator output:**


.. code::


   Error in analyzing file.
   cannot identify image file '/corpus/file-scraper/tests/data/image_jp2/invalid__header_box_missing_bytes.jp2'
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-file-scraper/09c3deaa-0d7d-48b2-b651-422995356f6b:

:ref:`file-scraper/09c3deaa-0d7d-48b2-b651-422995356f6b`
........................................................


**Validator output:**


.. code::


   Error in analyzing file.
   Truncated File Read
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-corpus/file/4a0b1b9a-6d4b-466a-982d-412f32c5c049:

:ref:`corpus/file/4a0b1b9a-6d4b-466a-982d-412f32c5c049`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file.
   cannot identify image file '/corpus/file-scraper/tests/data/image_png/invalid_1.2_no_IHDR.png'
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-file-scraper/6e0e263e-b413-4f0b-a304-ed1b69324c82:

:ref:`file-scraper/6e0e263e-b413-4f0b-a304-ed1b69324c82`
........................................................


**Validator output:**


.. code::


   Error in analyzing file.
   cannot identify image file '/corpus/file-scraper/tests/data/image_png/invalid_1.2_wrong_CRC.png'
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-corpus/file/a86e7a9e-e099-489a-b399-3eb1a500d7c9:

:ref:`corpus/file/a86e7a9e-e099-489a-b399-3eb1a500d7c9`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file.
   Missing dimensions
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-corpus/file/95040a99-efbf-4e85-989e-e54f46e304f8:

:ref:`corpus/file/95040a99-efbf-4e85-989e-e54f46e304f8`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file.
   cannot identify image file '/corpus/file-scraper/tests/data/image_tiff/invalid_6.0_payload_altered.tif'
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-file-scraper/6f442eac-99b3-4d19-946f-d91c6472129f:

:ref:`file-scraper/6f442eac-99b3-4d19-946f-d91c6472129f`
........................................................


**Validator output:**


.. code::


   Error in analyzing file.
   could not create decoder object
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-file-scraper/8e5c274c-f866-47e4-8d94-7f2b9ec9368b:

:ref:`file-scraper/8e5c274c-f866-47e4-8d94-7f2b9ec9368b`
........................................................


**Validator output:**


.. code::


   Error in analyzing file.
   could not create decoder object
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-file-scraper/ef8f4899-2396-4b46-adfc-bc96f84d2cdd:

:ref:`file-scraper/ef8f4899-2396-4b46-adfc-bc96f84d2cdd`
........................................................


**Validator output:**


.. code::


   Error in analyzing file.
   could not create decoder object
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-file-scraper/f7583972-f036-43a3-ab4a-a1583c41b0ea:

:ref:`file-scraper/f7583972-f036-43a3-ab4a-a1583c41b0ea`
........................................................


**Validator output:**


.. code::


   Error in analyzing file.
   could not create decoder object
   Extractor didn't produce any output streams.



----

.. _Pillow-11.3.0-corpus/file/64ffd610-755a-4b5b-8896-d152257dd24e:

:ref:`corpus/file/64ffd610-755a-4b5b-8896-d152257dd24e`
.......................................................


**Validator output:**


.. code::


   Error in analyzing file.
   cannot identify image file '/corpus/file-scraper/tests/data/image_x-adobe-dng/invalid_1.4_edited_header.dng'
   Extractor didn't produce any output streams.



----

.. _PNGcheck 4.0.0:

PNGcheck 4.0.0
--------------


.. contents:: Files:
   :local:
   :depth: 1


.. _PNGcheck-4.0.0-corpus/file/aad28cd5-cfb7-4cba-bf0c-354a95811f71:

:ref:`corpus/file/aad28cd5-cfb7-4cba-bf0c-354a95811f71`
.......................................................


**Validator output:**


.. code::


   Pngcheck returned invalid return code: 2



----

.. _PNGcheck-4.0.0-corpus/file/4a0b1b9a-6d4b-466a-982d-412f32c5c049:

:ref:`corpus/file/4a0b1b9a-6d4b-466a-982d-412f32c5c049`
.......................................................


**Validator output:**


.. code::


   Pngcheck returned invalid return code: 2



----

.. _PNGcheck-4.0.0-file-scraper/6e0e263e-b413-4f0b-a304-ed1b69324c82:

:ref:`file-scraper/6e0e263e-b413-4f0b-a304-ed1b69324c82`
........................................................


**Validator output:**


.. code::


   Pngcheck returned invalid return code: 2



----

.. _pymediainfo 7.0.1:

pymediainfo 7.0.1
-----------------


.. contents:: Files:
   :local:
   :depth: 1


.. _pymediainfo-7.0.1-corpus/file/703c3532-6341-421a-b4b2-a2a3ab7fab89:

:ref:`corpus/file/703c3532-6341-421a-b4b2-a2a3ab7fab89`
.......................................................


**Validator output:**


.. code::


   The file is truncated.
   File contains a truncated track.
   Extractor didn't produce any output streams.



----

.. _pymediainfo-7.0.1-file-scraper/d3d095af-df79-4427-be70-3392a0b1e672:

:ref:`file-scraper/d3d095af-df79-4427-be70-3392a0b1e672`
........................................................


**Validator output:**


.. code::


   The file is truncated.
   File contains a truncated track.
   Extractor didn't produce any output streams.



----

.. _pymediainfo-7.0.1-corpus/file/406e5d9c-da24-479b-a38f-be6d9cb8603a:

:ref:`corpus/file/406e5d9c-da24-479b-a38f-be6d9cb8603a`
.......................................................


**Validator output:**


.. code::


   The file is truncated.
   File contains a truncated track.
   Extractor didn't produce any output streams.



----

.. _pymediainfo-7.0.1-corpus/file/5e601373-3d79-4d3c-bf18-621440677296:

:ref:`corpus/file/5e601373-3d79-4d3c-bf18-621440677296`
.......................................................


**Validator output:**


.. code::


   The file is truncated.
   File contains a truncated track.
   Extractor didn't produce any output streams.



----

.. _pymediainfo-7.0.1-corpus/file/7b474fe4-ceba-46c0-9605-583dd8b56783:

:ref:`corpus/file/7b474fe4-ceba-46c0-9605-583dd8b56783`
.......................................................


**Validator output:**


.. code::


   The file is truncated.
   File contains a truncated track.
   Extractor didn't produce any output streams.



----

.. _pymediainfo-7.0.1-corpus/file/5a9a84c1-c73f-4051-98c8-92772cc30863:

:ref:`corpus/file/5a9a84c1-c73f-4051-98c8-92772cc30863`
.......................................................


**Validator output:**


.. code::


   The file is truncated.
   File contains a truncated track.
   Extractor didn't produce any output streams.



----

.. _pymediainfo-7.0.1-corpus/file/23e0ece3-63a9-41db-9c73-6bdfa4ce7adf:

:ref:`corpus/file/23e0ece3-63a9-41db-9c73-6bdfa4ce7adf`
.......................................................


**Validator output:**


.. code::


   The file is truncated.
   No audio, video tracks or images found.
   File contains a truncated track.
   Extractor didn't produce any output streams.



----

.. _pymediainfo-7.0.1-file-scraper/688c187d-6767-46bd-ad9d-bbef1df69d53:

:ref:`file-scraper/688c187d-6767-46bd-ad9d-bbef1df69d53`
........................................................


**Validator output:**


.. code::


   The file is truncated.
   File contains a truncated track.
   Extractor didn't produce any output streams.



----

.. _Validator.nu 20.6.30:

Validator.nu 20.6.30
--------------------


.. contents:: Files:
   :local:
   :depth: 1


.. _Validator.nu-20.6.30-file-scraper/65e97681-3a6c-4416-b4ff-b501a4f8a06b:

:ref:`file-scraper/65e97681-3a6c-4416-b4ff-b501a4f8a06b`
........................................................


**Validator output:**


.. code::


   "file:/corpus/file-scraper/tests/data/text_html/invalid_4.01_nodoctype.html":1.1-1.6: error: Start tag seen without seeing a doctype first. Expected “<!DOCTYPE html>”.
   Vnu returned invalid return code: 1
   "file:/corpus/file-scraper/tests/data/text_html/invalid_4.01_nodoctype.html":1.1-1.6: error: Start tag seen without seeing a doctype first. Expected “<!DOCTYPE html>”.
   Extractor didn't produce any output streams.



----

.. _Validator.nu-20.6.30-file-scraper/c45812d5-67b4-4ef5-8645-45aaefb7e6e2:

:ref:`file-scraper/c45812d5-67b4-4ef5-8645-45aaefb7e6e2`
........................................................


**Validator output:**


.. code::


   "file:/corpus/file-scraper/tests/data/text_html/invalid_5_illegal_tags.html":9.1-9.12: error: Element “paragraafi” not allowed as child of element “body” in this context. (Suppressing further errors from this subtree.)
   Vnu returned invalid return code: 1
   "file:/corpus/file-scraper/tests/data/text_html/invalid_5_illegal_tags.html":9.1-9.12: error: Element “paragraafi” not allowed as child of element “body” in this context. (Suppressing further errors from this subtree.)
   Extractor didn't produce any output streams.



----

.. _Validator.nu-20.6.30-file-scraper/fa318d1f-0d26-40a3-b35c-16b979943a72:

:ref:`file-scraper/fa318d1f-0d26-40a3-b35c-16b979943a72`
........................................................


**Validator output:**


.. code::


   "file:/corpus/file-scraper/tests/data/text_html/invalid_5_nodoctype.html":1.1-1.6: error: Start tag seen without seeing a doctype first. Expected “<!DOCTYPE html>”.
   Vnu returned invalid return code: 1
   "file:/corpus/file-scraper/tests/data/text_html/invalid_5_nodoctype.html":1.1-1.6: error: Start tag seen without seeing a doctype first. Expected “<!DOCTYPE html>”.
   Extractor didn't produce any output streams.



----

.. _veraPDF 1.28.2:

veraPDF 1.28.2
--------------


.. contents:: Files:
   :local:
   :depth: 1


.. _veraPDF-1.28.2-corpus/file/e50f42f1-119e-441a-bbcb-b2545d2b152f:

:ref:`corpus/file/e50f42f1-119e-441a-bbcb-b2545d2b152f`
.......................................................


**Validator output:**


.. code::


   <?xml version="1.0" encoding="utf-8"?>
   <report>
     <buildInformation>
       <releaseDetails id="core" version="1.28.2" buildDate="2025-07-15T16:07:00+03:00"></releaseDetails>
       <releaseDetails id="validation-model" version="1.28.2" buildDate="2025-07-15T16:12:00+03:00"></releaseDetails>
       <releaseDetails id="gui" version="1.28.2" buildDate="2025-07-15T16:59:00+03:00"></releaseDetails>
     </buildInformation>
     <jobs>
       <job>
         <item size="889863">
           <name>/corpus/knowledge-base-data/data/too-long-string-pdf-a.pdf</name>
         </item>
         <validationReport jobEndStatus="normal" profileName="PDF/A-2B validation profile" statement="PDF file is not compliant with Validation Profile requirements." isCompliant="false">
           <details passedRules="143" failedRules="1" passedChecks="3120" failedChecks="1">
             <rule specification="ISO 19005-2:2011" clause="6.1.13" testNumber="3" status="failed" failedChecks="1">
               <description>A conforming file shall not contain any string longer than 32767 bytes</description>
               <object>CosString</object>
               <test>value.length() &lt; 32768</test>
               <check status="failed">
                 <context>root/indirectObjects[34](60 0)/directObject[0]/values[2]</context>
                 <errorMessage>String length (57944) exceeded 32767</errorMessage>
               </check>
             </rule>
           </details>
         </validationReport>
         <duration start="1790925459433" finish="1790925460542">00:00:01.109</duration>
       </job>
     </jobs>
     <batchSummary totalJobs="1" failedToParse="0" encrypted="0" outOfMemory="0" veraExceptions="0">
       <validationReports compliant="0" nonCompliant="1" failedJobs="0">1</validationReports>
       <featureReports failedJobs="0">0</featureReports>
       <repairReports failedJobs="0">0</repairReports>
       <duration start="1790925459309" finish="1790925460581">00:00:01.272</duration>
     </batchSummary>
   </report>
   MIME type (:unav) with version (:unav) is not supported.



----

.. _veraPDF 1.30.4:

veraPDF 1.30.4
--------------


.. contents:: Files:
   :local:
   :depth: 1


.. _veraPDF-1.30.4-file-scraper/114f7207-5dc9-491b-a978-2394e6b8cc92:

:ref:`file-scraper/114f7207-5dc9-491b-a978-2394e6b8cc92`
........................................................


**Validator output:**


.. code::


   <?xml version="1.0" encoding="utf-8"?>
   <report>
     <buildInformation>
       <releaseDetails id="core" version="1.30.4" buildDate="2026-11-09T13:08:00+02:00"></releaseDetails>
       <releaseDetails id="validation-model" version="1.30.4" buildDate="2026-11-09T13:11:00+02:00"></releaseDetails>
       <releaseDetails id="apps" version="1.30.4" buildDate="2026-11-09T13:40:00+02:00"></releaseDetails>
     </buildInformation>
     <jobs>
       <job>
         <item size="23072">
           <name>/corpus/file-scraper/tests/data/application_pdf/invalid_A-1a_payload_altered.pdf</name>
         </item>
         <taskException type="PARSE" isExecuted="true" isSuccess="false">
           <duration start="1796726751415" finish="1796726751496">00:00:00.081</duration>
           <exceptionMessage>Exception: Couldn't parse stream caused by exception: can not locate xref table</exceptionMessage>
         </taskException>
         <duration start="1796726751415" finish="1796726751496">00:00:00.081</duration>
       </job>
     </jobs>
     <batchSummary totalJobs="1" failedToParse="1" encrypted="0" outOfMemory="0" veraExceptions="0">
       <validationReports compliant="0" nonCompliant="0" failedJobs="1">1</validationReports>
       <featureReports failedJobs="0">0</featureReports>
       <repairReports failedJobs="0">0</repairReports>
       <duration start="1796726751387" finish="1796726751514">00:00:00.127</duration>
     </batchSummary>
   </report>
   MIME type (:unav) with version (:unav) is not supported.



----

.. _veraPDF-1.30.4-file-scraper/cc51790d-b251-4e1a-ac86-3980981d3ee6:

:ref:`file-scraper/cc51790d-b251-4e1a-ac86-3980981d3ee6`
........................................................


**Validator output:**


.. code::


   <?xml version="1.0" encoding="utf-8"?>
   <report>
     <buildInformation>
       <releaseDetails id="core" version="1.30.4" buildDate="2026-11-09T13:08:00+02:00"></releaseDetails>
       <releaseDetails id="validation-model" version="1.30.4" buildDate="2026-11-09T13:11:00+02:00"></releaseDetails>
       <releaseDetails id="apps" version="1.30.4" buildDate="2026-11-09T13:40:00+02:00"></releaseDetails>
     </buildInformation>
     <jobs>
       <job>
         <item size="23056">
           <name>/corpus/file-scraper/tests/data/application_pdf/invalid_A-1a_removed_xref.pdf</name>
         </item>
         <taskException type="PARSE" isExecuted="true" isSuccess="false">
           <duration start="1796726756459" finish="1796726756541">00:00:00.082</duration>
           <exceptionMessage>Exception: Couldn't parse stream caused by exception: End of file is reached</exceptionMessage>
         </taskException>
         <duration start="1796726756459" finish="1796726756541">00:00:00.082</duration>
       </job>
     </jobs>
     <batchSummary totalJobs="1" failedToParse="1" encrypted="0" outOfMemory="0" veraExceptions="0">
       <validationReports compliant="0" nonCompliant="0" failedJobs="1">1</validationReports>
       <featureReports failedJobs="0">0</featureReports>
       <repairReports failedJobs="0">0</repairReports>
       <duration start="1796726756431" finish="1796726756565">00:00:00.134</duration>
     </batchSummary>
   </report>
   MIME type (:unav) with version (:unav) is not supported.



----

.. _veraPDF-1.30.4-corpus/file/aeba886f-4060-45f0-ab1b-fde9471cc63d:

:ref:`corpus/file/aeba886f-4060-45f0-ab1b-fde9471cc63d`
.......................................................


**Validator output:**


.. code::


   <?xml version="1.0" encoding="utf-8"?>
   <report>
     <buildInformation>
       <releaseDetails id="core" version="1.30.4" buildDate="2026-11-09T13:08:00+02:00"></releaseDetails>
       <releaseDetails id="validation-model" version="1.30.4" buildDate="2026-11-09T13:11:00+02:00"></releaseDetails>
       <releaseDetails id="apps" version="1.30.4" buildDate="2026-11-09T13:40:00+02:00"></releaseDetails>
     </buildInformation>
     <jobs>
       <job>
         <item size="695">
           <name>/corpus/file-scraper/tests/data/application_pdf/invalid_A-1b_compressed_metadata.pdf</name>
         </item>
         <taskException type="PARSE" isExecuted="true" isSuccess="false">
           <duration start="1796726769162" finish="1796726769257">00:00:00.095</duration>
           <exceptionMessage>Exception: Couldn't parse stream caused by exception: Pages not found</exceptionMessage>
         </taskException>
         <duration start="1796726769162" finish="1796726769257">00:00:00.095</duration>
       </job>
     </jobs>
     <batchSummary totalJobs="1" failedToParse="1" encrypted="0" outOfMemory="0" veraExceptions="0">
       <validationReports compliant="0" nonCompliant="0" failedJobs="1">1</validationReports>
       <featureReports failedJobs="0">0</featureReports>
       <repairReports failedJobs="0">0</repairReports>
       <duration start="1796726769123" finish="1796726769288">00:00:00.165</duration>
     </batchSummary>
   </report>
   MIME type (:unav) with version (:unav) is not supported.



----

.. _veraPDF-1.30.4-file-scraper/a4992834-6697-48b5-a104-e70c7dee22eb:

:ref:`file-scraper/a4992834-6697-48b5-a104-e70c7dee22eb`
........................................................


**Validator output:**


.. code::


   <?xml version="1.0" encoding="utf-8"?>
   <report>
     <buildInformation>
       <releaseDetails id="core" version="1.30.4" buildDate="2026-11-09T13:08:00+02:00"></releaseDetails>
       <releaseDetails id="validation-model" version="1.30.4" buildDate="2026-11-09T13:11:00+02:00"></releaseDetails>
       <releaseDetails id="apps" version="1.30.4" buildDate="2026-11-09T13:40:00+02:00"></releaseDetails>
     </buildInformation>
     <jobs>
       <job>
         <item size="12778">
           <name>/corpus/file-scraper/tests/data/application_pdf/invalid_A-2b_payload_altered.pdf</name>
         </item>
         <taskException type="PARSE" isExecuted="true" isSuccess="false">
           <duration start="1796726782601" finish="1796726782674">00:00:00.073</duration>
           <exceptionMessage>Exception: Couldn't parse stream caused by exception: can not locate xref table</exceptionMessage>
         </taskException>
         <duration start="1796726782601" finish="1796726782674">00:00:00.073</duration>
       </job>
     </jobs>
     <batchSummary totalJobs="1" failedToParse="1" encrypted="0" outOfMemory="0" veraExceptions="0">
       <validationReports compliant="0" nonCompliant="0" failedJobs="1">1</validationReports>
       <featureReports failedJobs="0">0</featureReports>
       <repairReports failedJobs="0">0</repairReports>
       <duration start="1796726782566" finish="1796726782701">00:00:00.135</duration>
     </batchSummary>
   </report>
   MIME type (:unav) with version (:unav) is not supported.



----

.. _veraPDF-1.30.4-file-scraper/0de7ba37-03da-4f5b-9928-404bdececd42:

:ref:`file-scraper/0de7ba37-03da-4f5b-9928-404bdececd42`
........................................................


**Validator output:**


.. code::


   <?xml version="1.0" encoding="utf-8"?>
   <report>
     <buildInformation>
       <releaseDetails id="core" version="1.30.4" buildDate="2026-11-09T13:08:00+02:00"></releaseDetails>
       <releaseDetails id="validation-model" version="1.30.4" buildDate="2026-11-09T13:11:00+02:00"></releaseDetails>
       <releaseDetails id="apps" version="1.30.4" buildDate="2026-11-09T13:40:00+02:00"></releaseDetails>
     </buildInformation>
     <jobs>
       <job>
         <item size="12785">
           <name>/corpus/file-scraper/tests/data/application_pdf/invalid_A-2b_removed_xref.pdf</name>
         </item>
         <taskException type="PARSE" isExecuted="true" isSuccess="false">
           <duration start="1796726788124" finish="1796726788219">00:00:00.095</duration>
           <exceptionMessage>Exception: Couldn't parse stream caused by exception: End of file is reached</exceptionMessage>
         </taskException>
         <duration start="1796726788124" finish="1796726788219">00:00:00.095</duration>
       </job>
     </jobs>
     <batchSummary totalJobs="1" failedToParse="1" encrypted="0" outOfMemory="0" veraExceptions="0">
       <validationReports compliant="0" nonCompliant="0" failedJobs="1">1</validationReports>
       <featureReports failedJobs="0">0</featureReports>
       <repairReports failedJobs="0">0</repairReports>
       <duration start="1796726788090" finish="1796726788238">00:00:00.148</duration>
     </batchSummary>
   </report>
   MIME type (:unav) with version (:unav) is not supported.



----

.. _veraPDF-1.30.4-file-scraper/605fba04-371d-4de8-a1cc-a07bd4c80660:

:ref:`file-scraper/605fba04-371d-4de8-a1cc-a07bd4c80660`
........................................................


**Validator output:**


.. code::


   <?xml version="1.0" encoding="utf-8"?>
   <report>
     <buildInformation>
       <releaseDetails id="core" version="1.30.4" buildDate="2026-11-09T13:08:00+02:00"></releaseDetails>
       <releaseDetails id="validation-model" version="1.30.4" buildDate="2026-11-09T13:11:00+02:00"></releaseDetails>
       <releaseDetails id="apps" version="1.30.4" buildDate="2026-11-09T13:40:00+02:00"></releaseDetails>
     </buildInformation>
     <jobs>
       <job>
         <item size="12805">
           <name>/corpus/file-scraper/tests/data/application_pdf/invalid_A-2b_wrong_version.pdf</name>
         </item>
         <validationReport jobEndStatus="normal" profileName="PDF/A-2b validation profile" statement="PDF file is not compliant with Validation Profile requirements." isCompliant="false">
           <details passedRules="143" failedRules="1" passedChecks="683" failedChecks="1">
             <rule specification="ISO 19005-2:2011" clause="6.1.2" testNumber="1" status="failed" failedChecks="1">
               <description>The file header shall begin at byte zero and shall consist of "%PDF-1.n" followed by a single EOL marker, where 'n' is a single digit number between 0 (30h) and 7 (37h)</description>
               <object>CosDocument</object>
               <test>headerOffset == 0 &amp;&amp; /^%PDF-1\.[0-7]$/.test(header)</test>
               <check status="failed">
                 <context>root</context>
                 <errorMessage>File header %PDF-1.8 (offset = 0) starts at non-zero offset or does not match the pattern %PDF-1.n, where 'n' is a single digit number between 0 and 7</errorMessage>
               </check>
             </rule>
           </details>
         </validationReport>
         <duration start="1796726794085" finish="1796726794907">00:00:00.822</duration>
       </job>
     </jobs>
     <batchSummary totalJobs="1" failedToParse="0" encrypted="0" outOfMemory="0" veraExceptions="0">
       <validationReports compliant="0" nonCompliant="1" failedJobs="0">1</validationReports>
       <featureReports failedJobs="0">0</featureReports>
       <repairReports failedJobs="0">0</repairReports>
       <duration start="1796726793948" finish="1796726794938">00:00:00.990</duration>
     </batchSummary>
   </report>
   MIME type (:unav) with version (:unav) is not supported.



----

.. _veraPDF-1.30.4-file-scraper/87af55ef-9b6e-4f05-8c04-3e146c310efe:

:ref:`file-scraper/87af55ef-9b6e-4f05-8c04-3e146c310efe`
........................................................


**Validator output:**


.. code::


   <?xml version="1.0" encoding="utf-8"?>
   <report>
     <buildInformation>
       <releaseDetails id="core" version="1.30.4" buildDate="2026-11-09T13:08:00+02:00"></releaseDetails>
       <releaseDetails id="validation-model" version="1.30.4" buildDate="2026-11-09T13:11:00+02:00"></releaseDetails>
       <releaseDetails id="apps" version="1.30.4" buildDate="2026-11-09T13:40:00+02:00"></releaseDetails>
     </buildInformation>
     <jobs>
       <job>
         <item size="12717">
           <name>/corpus/file-scraper/tests/data/application_pdf/invalid_A-3b_payload_altered.pdf</name>
         </item>
         <taskException type="PARSE" isExecuted="true" isSuccess="false">
           <duration start="1796726807343" finish="1796726807415">00:00:00.072</duration>
           <exceptionMessage>Exception: Couldn't parse stream caused by exception: can not locate xref table</exceptionMessage>
         </taskException>
         <duration start="1796726807343" finish="1796726807415">00:00:00.072</duration>
       </job>
     </jobs>
     <batchSummary totalJobs="1" failedToParse="1" encrypted="0" outOfMemory="0" veraExceptions="0">
       <validationReports compliant="0" nonCompliant="0" failedJobs="1">1</validationReports>
       <featureReports failedJobs="0">0</featureReports>
       <repairReports failedJobs="0">0</repairReports>
       <duration start="1796726807315" finish="1796726807436">00:00:00.121</duration>
     </batchSummary>
   </report>
   MIME type (:unav) with version (:unav) is not supported.



----

.. _veraPDF-1.30.4-file-scraper/f1856ee2-1690-43f1-8902-516dd6ba077e:

:ref:`file-scraper/f1856ee2-1690-43f1-8902-516dd6ba077e`
........................................................


**Validator output:**


.. code::


   <?xml version="1.0" encoding="utf-8"?>
   <report>
     <buildInformation>
       <releaseDetails id="core" version="1.30.4" buildDate="2026-11-09T13:08:00+02:00"></releaseDetails>
       <releaseDetails id="validation-model" version="1.30.4" buildDate="2026-11-09T13:11:00+02:00"></releaseDetails>
       <releaseDetails id="apps" version="1.30.4" buildDate="2026-11-09T13:40:00+02:00"></releaseDetails>
     </buildInformation>
     <jobs>
       <job>
         <item size="12785">
           <name>/corpus/file-scraper/tests/data/application_pdf/invalid_A-3b_removed_xref.pdf</name>
         </item>
         <taskException type="PARSE" isExecuted="true" isSuccess="false">
           <duration start="1796726814280" finish="1796726814497">00:00:00.217</duration>
           <exceptionMessage>Exception: Couldn't parse stream caused by exception: End of file is reached</exceptionMessage>
         </taskException>
         <duration start="1796726814280" finish="1796726814497">00:00:00.217</duration>
       </job>
     </jobs>
     <batchSummary totalJobs="1" failedToParse="1" encrypted="0" outOfMemory="0" veraExceptions="0">
       <validationReports compliant="0" nonCompliant="0" failedJobs="1">1</validationReports>
       <featureReports failedJobs="0">0</featureReports>
       <repairReports failedJobs="0">0</repairReports>
       <duration start="1796726814234" finish="1796726814568">00:00:00.334</duration>
     </batchSummary>
   </report>
   MIME type (:unav) with version (:unav) is not supported.



----

.. _veraPDF-1.30.4-file-scraper/467e9ad2-a091-4af1-b364-fee4ce6fa320:

:ref:`file-scraper/467e9ad2-a091-4af1-b364-fee4ce6fa320`
........................................................


**Validator output:**


.. code::


   <?xml version="1.0" encoding="utf-8"?>
   <report>
     <buildInformation>
       <releaseDetails id="core" version="1.30.4" buildDate="2026-11-09T13:08:00+02:00"></releaseDetails>
       <releaseDetails id="validation-model" version="1.30.4" buildDate="2026-11-09T13:11:00+02:00"></releaseDetails>
       <releaseDetails id="apps" version="1.30.4" buildDate="2026-11-09T13:40:00+02:00"></releaseDetails>
     </buildInformation>
     <jobs>
       <job>
         <item size="12805">
           <name>/corpus/file-scraper/tests/data/application_pdf/invalid_A-3b_wrong_version.pdf</name>
         </item>
         <validationReport jobEndStatus="normal" profileName="PDF/A-3b validation profile" statement="PDF file is not compliant with Validation Profile requirements." isCompliant="false">
           <details passedRules="145" failedRules="1" passedChecks="683" failedChecks="1">
             <rule specification="ISO 19005-3:2012" clause="6.1.2" testNumber="1" status="failed" failedChecks="1">
               <description>The file header shall begin at byte zero and shall consist of "%PDF-1.n" followed by a single EOL marker, where 'n' is a single digit number between 0 (30h) and 7 (37h)</description>
               <object>CosDocument</object>
               <test>headerOffset == 0 &amp;&amp; /^%PDF-1\.[0-7]$/.test(header)</test>
               <check status="failed">
                 <context>root</context>
                 <errorMessage>File header %PDF-1.8 (offset = 0) starts at non-zero offset or does not match the pattern %PDF-1.n, where 'n' is a single digit number between 0 and 7</errorMessage>
               </check>
             </rule>
           </details>
         </validationReport>
         <duration start="1796726821504" finish="1796726822575">00:00:01.071</duration>
       </job>
     </jobs>
     <batchSummary totalJobs="1" failedToParse="0" encrypted="0" outOfMemory="0" veraExceptions="0">
       <validationReports compliant="0" nonCompliant="1" failedJobs="0">1</validationReports>
       <featureReports failedJobs="0">0</featureReports>
       <repairReports failedJobs="0">0</repairReports>
       <duration start="1796726821336" finish="1796726822643">00:00:01.307</duration>
     </batchSummary>
   </report>
   MIME type (:unav) with version (:unav) is not supported.



----

.. _Warchaeology 5.0.0:

Warchaeology 5.0.0
------------------


.. contents:: Files:
   :local:
   :depth: 1


.. _Warchaeology-5.0.0-corpus/file/74820ea6-74a6-4377-98fd-95223b117dfd:

:ref:`corpus/file/74820ea6-74a6-4377-98fd-95223b117dfd`
.......................................................


**Validator output:**


.. code::


   No WARC records found in file
   MIME type application/warc with version (:unav) is not supported.



----

.. _Warchaeology-5.0.0-corpus/file/9821c146-4b93-4d55-9013-3b8b6aee718e:

:ref:`corpus/file/9821c146-4b93-4d55-9013-3b8b6aee718e`
.......................................................


**Validator output:**


.. code::


   gowarc: missing required field: WARC-Date



----

.. _Warchaeology-5.0.0-corpus/file/3b5e39f7-d60c-4249-bb75-aa9101766866:

:ref:`corpus/file/3b5e39f7-d60c-4249-bb75-aa9101766866`
.......................................................


**Validator output:**


.. code::


   gowarc: missing carriage return on line "WARC/1.0" at line 1
   gowarc: missing carriage return at line 2
   gowarc: missing carriage return at line 3
   gowarc: missing carriage return at line 4
   gowarc: missing carriage return at line 5
   gowarc: missing carriage return at line 6
   content length mismatch: header 83, actual 81
   too few bytes in end of record marker. Expected "\r\n\r\n", was ""



----

.. _Warchaeology-5.0.0-corpus/file/29bf4fa6-d087-42e0-8ba1-8b7c6f8b4baf:

:ref:`corpus/file/29bf4fa6-d087-42e0-8ba1-8b7c6f8b4baf`
.......................................................


**Validator output:**


.. code::


   missing line separator at end of http headers



----

.. _Warchaeology-5.0.0-corpus/file/f1c70f29-d297-43a6-b57f-54b188a70124:

:ref:`corpus/file/f1c70f29-d297-43a6-b57f-54b188a70124`
.......................................................


**Validator output:**


.. code::


   payload: wrong digest: expected sha1:2aae6c35c94fcfb415dbe95f408b9ce91ee846ed, computed: sha1:167f4441dcfe297e2d8f641af29246f7ae8382a5



----

.. _Warchaeology-5.0.0-corpus/file/7e3fd354-3fe9-4e8d-834e-c5e5781b3b75:

:ref:`corpus/file/7e3fd354-3fe9-4e8d-834e-c5e5781b3b75`
.......................................................


**Validator output:**


.. code::


   No WARC records found in file
   MIME type application/warc with version (:unav) is not supported.



----

.. _warctools (:unac):

warctools (:unac)
-----------------


.. contents:: Files:
   :local:
   :depth: 1


.. _warctools-(:unac)-file-scraper/b2dba2c5-c384-425a-9643-7d1f22fd00d1:

:ref:`file-scraper/b2dba2c5-c384-425a-9643-7d1f22fd00d1`
........................................................


**Validator output:**


.. code::


   Warctools returned invalid return code: 255
   warc errors at /corpus/file-scraper/tests/data/application_warc/invalid_0.17_too_short_content_length.warc:284
   [('ignored line', b' world\r\n')]
   warc errors at /corpus/file-scraper/tests/data/application_warc/invalid_0.17_too_short_content_length.warc:284
   Extractor didn't produce any output streams.



----

.. _warctools-(:unac)-file-scraper/4fbf3a98-390d-4f0b-9cd6-300f733fa93a:

:ref:`file-scraper/4fbf3a98-390d-4f0b-9cd6-300f733fa93a`
........................................................


**Validator output:**


.. code::


   Warctools returned invalid return code: 255
   warc errors at /corpus/file-scraper/tests/data/application_warc/invalid_0.18_too_short_content_length.warc:288
   [('ignored line', b' =)\r\n')]
   warc errors at /corpus/file-scraper/tests/data/application_warc/invalid_0.18_too_short_content_length.warc:288
   Extractor didn't produce any output streams.



----

.. _warctools-(:unac)-corpus/file/3b5e39f7-d60c-4249-bb75-aa9101766866:

:ref:`corpus/file/3b5e39f7-d60c-4249-bb75-aa9101766866`
.......................................................


**Validator output:**


.. code::


   Warctools returned invalid return code: 255
   warc errors at /corpus/file-scraper/tests/data/application_warc/invalid_1.0_no_carriage_return.warc (offset not available)
   [('incorrect newline in version', b'\n'), ('incorrect newline in header', b'\n'), ('incorrect newline in header', b'\n'), ('incorrect newline in header', b'\n'), ('incorrect newline in header', b'\n'), ('incorrect newline in header', b'\n')]
   warc errors at /corpus/file-scraper/tests/data/application_warc/invalid_1.0_no_carriage_return.warc (offset not available)
   [('incorrect newline in version', b'\n'), ('incorrect newline in header', b'\n'), ('incorrect newline in header', b'\n'), ('incorrect newline in header', b'\n'), ('incorrect newline in header', b'\n'), ('incorrect newline in header', b'\n')]
   Extractor didn't produce any output streams.



----

.. _warctools-(:unac)-corpus/file/29bf4fa6-d087-42e0-8ba1-8b7c6f8b4baf:

:ref:`corpus/file/29bf4fa6-d087-42e0-8ba1-8b7c6f8b4baf`
.......................................................


**Validator output:**


.. code::


   Warctools returned invalid return code: 255
   warc errors at /corpus/file-scraper/tests/data/application_warc/invalid_1.0_too_short_content_length.warc:288
   [('ignored line', b'<html><body>Hello World</body></html>\r\n')]
   warc errors at /corpus/file-scraper/tests/data/application_warc/invalid_1.0_too_short_content_length.warc:288
   Extractor didn't produce any output streams.



----

.. _warctools-(:unac)-corpus/file/7e3fd354-3fe9-4e8d-834e-c5e5781b3b75:

:ref:`corpus/file/7e3fd354-3fe9-4e8d-834e-c5e5781b3b75`
.......................................................


**Validator output:**


.. code::


   Warctools returned invalid return code: 255
   Exception: Compressed file ended before the end-of-stream marker was reached
   Exception: Compressed file ended before the end-of-stream marker was reached
   Extractor didn't produce any output streams.



----

EOF
