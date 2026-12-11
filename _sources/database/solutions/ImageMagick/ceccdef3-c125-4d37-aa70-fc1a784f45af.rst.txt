.. _ceccdef3-c125-4d37-aa70-fc1a784f45af:

======================================================================
Stream error while reading JP2 Header box: box length is inconsistent.
======================================================================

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
   * - ImageMagick
     - 6.9.13-25, 6.9.13-61
     - 


.. list-table::
   :align: center

   * - **File format**
     - **Version**
     - **Documentation**
     - **Description**
     - **Source**
   * - image/jp2
     - (:unap)
     - 
     - 
     - :ref:`corpus <file-scraper/1d48d922-47b3-4edf-a383-b0d86c3ebd84>`

--------
Analyses
--------

No investigations yet.

.. note::

	To help, share and save knowledge about fixing validation errors, please see: https://github.com/Digital-Preservation-Finland/knowledge-base/tree/master/.github/CONTRIBUTING.rst

------------------
Possible solutions
------------------
.. contents::
   :local:

No remediation determined. All solutions are listed :ref:`here <solutions-list>`.

.. note::

	To update or provide a solution, please see: https://github.com/Digital-Preservation-Finland/knowledge-base/tree/master/.github/CONTRIBUTING.rst
--------------
Output example
--------------

::


	Error in analyzing file
	Stream error while reading JP2 Header box: box length is inconsistent.
	 `OpenJP2' @ error/jp2.c/JP2ErrorHandler/197


------------------
Notes on the error
------------------




------------------------------
Related errors by source files
------------------------------

::

	ImageMagick:	Error in analyzing file
	ImageMagick:	Extractor didn't produce any output streams.
	ImageMagick:	Stream error while reading JP2 Header box: box length is inconsistent.
	jpylyzer:	<containsColourSpecificationBox>False
	jpylyzer:	<containsContiguousCodestreamBox>False
	jpylyzer:	<containsImageHeaderBox>False
	jpylyzer:	<firstJP2HeaderBoxIsImageHeaderBox>False
	jpylyzer:	<locationJP2HeaderBoxIsValid>False
	jpylyzer:	<warning>ignoring unknown box
	Pillow:	cannot identify image file

Notice: any operation suggested on this page should be carefully considered before use, as this article is in continuous development. Data is available at https://github.com/Digital-Preservation-Finland/knowledge-base.
