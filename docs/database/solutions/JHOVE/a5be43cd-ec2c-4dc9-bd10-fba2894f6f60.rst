.. _a5be43cd-ec2c-4dc9-bd10-fba2894f6f60:

===============================
Invalid character in hex string
===============================

.. contents::
   :depth: 2

--------------
Classification
--------------

.. list-table::
   :align: center

   * - **Validator**
     - **Validator version**
     - **Error message type**
   * - jhove
     - 1.32.1
     - 


.. list-table::
   :align: center

   * - **File format**
     - **Version**
     - **Documentation**
     - **Description**
     - **Source**
   * - application/pdf
     - 1.3
     - 
     - Govdocs1 set
     - `OPF <https://github.com/openpreserve/format-corpus/tree/master/govdocs1-error-pdfs/error_set_2/509284.pdf>`__
   * - application/pdf
     - A-2b
     - `ISO 19005-2:2011 <https://pdfa.org/resource/iso-19005-2-pdf-a-2>`__
     - 
     - `OPF <https://github.com/openpreserve/format-corpus/tree/master/jhove-errors/PDF-HUL-11/Hawes%20et%20al_2024_Comparing%20the%20Carbon%20Footprints%20of%20Urban%20and%20Conventional%20Agriculture.pdf>`__
   * - application/pdf
     - 1.5
     - 
     - Govdocs1 set
     - `OPF <https://github.com/openpreserve/format-corpus/tree/master/govdocs1-error-pdfs/error_set_2/150277.pdf>`__
   * - application/pdf
     - 1.3
     - 
     - Govdocs1 set
     - `OPF <https://github.com/openpreserve/format-corpus/tree/master/govdocs1-error-pdfs/error_set_2/073439.pdf>`__
   * - application/pdf
     - 1.3
     - 
     - 
     - `OPF <https://github.com/openpreserve/format-corpus/tree/master/jhove-errors/PDF-HUL-11/S2053273314007578.pdf>`__
   * - application/pdf
     - 1.5
     - 
     - Govdocs1 set
     - `OPF <https://github.com/openpreserve/format-corpus/tree/master/govdocs1-error-pdfs/error_set_2/498264.pdf>`__

--------
Analyses
--------

Analysis
========



PDF-HUL-67. Unsupported character in a hexadecimal character string.

Is it a bug in the validating software? - 


------------------
Possible solutions
------------------
.. contents::
   :local:


Remake PDF with Acrobat Reader
==============================

The suggestion
~~~~~~~~~~~~~~

Open the file with Acrobat Reader and save it as a new file without any changes to the content.

Execution
~~~~~~~~~~~~~~~~~

	

Tested with: 

Effects
~~~~~~~



Justification
~~~~~~~~~~~~~

Acrobat Reader is a standard implementation for PDF.

Migrated files
~~~~~~~~~~~~~~

--------------
Output example
--------------




------------------
Notes on the error
------------------




------------------------------
Related errors by source files
------------------------------

::

	Ghostscript:	A closing mark (] or >>) had no matching mark, ignoring the closing mark
	ghostscript:	Adobe PSL 1.2e for Canon
	Ghostscript:	An embedded font is invalid
	Ghostscript:	A page ended after a BT had been executed and without a mtching ET
	Ghostscript:	BT found inside a text block
	Ghostscript:	degenerate text matrix
	Ghostscript:	encountered more q than Q
	Ghostscript:	encountered more Q than q
	Ghostscript:	error executing PDF token
	Ghostscript:	error reading a stream
	Ghostscript:	ET found outside text block
	Ghostscript:	garbage left on stack
	Ghostscript:	ignoring zlib error: incorrect data check
	Ghostscript:	Incorrect /Length for stream object
	Ghostscript:	integer overflowed
	Ghostscript:	Invalid number format: scientific notation
	Ghostscript:	invalid operator used in text block
	Ghostscript:	'loca' length .* is greater than numGlyphs .* in the font .*
	Ghostscript:	malformed number
	Ghostscript:	missing white space after number
	Ghostscript:	non standard operator found - ignoring
	Ghostscript:	number uses illegal exponent form
	Ghostscript:	Page drawing error occurred.
	Ghostscript:	Possible missing white space between operators
	Ghostscript:	recoverable image error
	Ghostscript:	startxref offset invalid
	Ghostscript:	text operator outside text block
	Ghostscript:	unbalanced or unescaped character '(' in string
	Ghostscript:	xref table was repaired
	jhove:	Improperly nested array delimiters
	jhove:	Invalid character in hex string
	JHOVE:	Invalid indirect destination - referenced object '
	jhove:	Lexical error
	veraPDF:	XMP property does not correspond to type
	veraPDF:	XMP property does not correspond to type null
	veraPDF:	XMP property is either not predefined, or is not defined in any XMP extension schema

Notice: any operation suggested on this page should be carefully considered before use, as this article is in continuous development. Data is available at https://github.com/Digital-Preservation-Finland/knowledge-base.
