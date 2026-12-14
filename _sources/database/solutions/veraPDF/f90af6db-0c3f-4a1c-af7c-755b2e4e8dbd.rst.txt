.. _f90af6db-0c3f-4a1c-af7c-755b2e4e8dbd:

====================================================================================
XMP property is either not predefined, or is not defined in any XMP extension schema
====================================================================================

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
   * - veraPDF
     - 1.28.2, 1.30.4
     - 


.. list-table::
   :align: center

   * - **File format**
     - **Version**
     - **Documentation**
     - **Description**
     - **Source**
   * - application/pdf
     - A-2b
     - `ISO 19005-2:2011 <https://pdfa.org/resource/iso-19005-2-pdf-a-2>`__
     - 
     - `OPF <https://github.com/openpreserve/format-corpus/tree/master/jhove-errors/PDF-HUL-11/Hawes%20et%20al_2024_Comparing%20the%20Carbon%20Footprints%20of%20Urban%20and%20Conventional%20Agriculture.pdf>`__
   * - application/pdf
     - A-2b
     - `ISO 19005-2:2011 <https://pdfa.org/resource/iso-19005-2-pdf-a-2>`__
     - 
     - `OPF <https://github.com/openpreserve/format-corpus/tree/master/jhove-errors/PDF-HUL-66/s41589-021-00892-6.pdf>`__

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


	<?xml version="1.0" encoding="utf-8"?>
	<report>
	  <buildInformation>
	    <releaseDetails id="core" version="1.28.2" buildDate="2025-07-15T16:07:00+03:00"></releaseDetails>
	    <releaseDetails id="validation-model" version="1.28.2" buildDate="2025-07-15T16:12:00+03:00"></releaseDetails>
	    <releaseDetails id="gui" version="1.28.2" buildDate="2025-07-15T16:59:00+03:00"></releaseDetails>
	  </buildInformation>
	  <jobs>
	    <job>
	      <item size="5879598">
	        <name>/corpus/format-corpus/jhove-errors/PDF-HUL-11/Hawes et al_2024_Comparing the Carbon Footprints of Urban and Conventional Agriculture.pdf</name>
	      </item>
	      <validationReport jobEndStatus="normal" profileName="PDF/A-2B validation profile" statement="PDF file is not compliant with Validation Profile requirements." isCompliant="false">
	        <details passedRules="142" failedRules="2" passedChecks="5167517" failedChecks="14">
	          <rule specification="ISO 19005-2:2011" clause="6.6.2.3.1" testNumber="1" status="failed" failedChecks="6">
	            <description>All properties specified in XMP form shall use either the predefined schemas defined in the XMP Specification, ISO 19005-1 or this part of ISO 19005, or any extension schemas that comply with 6.6.2.3.2</description>
	            <object>XMPProperty</object>
	            <test>isPredefinedInXMP2005 == true || isDefinedInMainPackage == true || isDefinedInCurrentPackage == true</test>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[12](http://ns.adobe.com/illustrator/1.0/ - illustrator:StartupProfile)</context>
	              <errorMessage>XMP property is either not predefined, or is not defined in any XMP extension schema</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[13](http://ns.adobe.com/illustrator/1.0/ - illustrator:CreatorSubTool)</context>
	              <errorMessage>XMP property is either not predefined, or is not defined in any XMP extension schema</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[14](http://ns.adobe.com/illustrator/1.0/ - illustrator:Type)</context>
	              <errorMessage>XMP property is either not predefined, or is not defined in any XMP extension schema</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[15](http://ns.adobe.com/xap/1.0/t/pg/ - xmpTPg:HasVisibleOverprint)</context>
	              <errorMessage>XMP property is either not predefined, or is not defined in any XMP extension schema</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[16](http://ns.adobe.com/xap/1.0/t/pg/ - xmpTPg:HasVisibleTransparency)</context>
	              <errorMessage>XMP property is either not predefined, or is not defined in any XMP extension schema</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[21](http://ns.adobe.com/xap/1.0/t/pg/ - xmpTPg:SwatchGroups)</context>
	              <errorMessage>XMP property is either not predefined, or is not defined in any XMP extension schema</errorMessage>
	            </check>
	          </rule>
	          <rule specification="ISO 19005-2:2011" clause="6.6.2.3.1" testNumber="2" status="failed" failedChecks="8">
	            <description>All properties specified in XMP form shall use either the predefined schemas defined in the XMP Specification, ISO 19005-1 or this part of ISO 19005, or any extension schemas that comply with 6.6.2.3.2</description>
	            <object>XMPProperty</object>
	            <test>isValueTypeCorrect == true</test>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[10](http://ns.adobe.com/xap/1.0/mm/ - xmpMM:DerivedFrom)</context>
	              <errorMessage>XMP property does not correspond to type resourceref</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[11](http://ns.adobe.com/xap/1.0/mm/ - xmpMM:History)</context>
	              <errorMessage>XMP property does not correspond to type seq resourceevent</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[12](http://ns.adobe.com/illustrator/1.0/ - illustrator:StartupProfile)</context>
	              <errorMessage>XMP property does not correspond to type null</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[13](http://ns.adobe.com/illustrator/1.0/ - illustrator:CreatorSubTool)</context>
	              <errorMessage>XMP property does not correspond to type null</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[14](http://ns.adobe.com/illustrator/1.0/ - illustrator:Type)</context>
	              <errorMessage>XMP property does not correspond to type null</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[15](http://ns.adobe.com/xap/1.0/t/pg/ - xmpTPg:HasVisibleOverprint)</context>
	              <errorMessage>XMP property does not correspond to type null</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[16](http://ns.adobe.com/xap/1.0/t/pg/ - xmpTPg:HasVisibleTransparency)</context>
	              <errorMessage>XMP property does not correspond to type null</errorMessage>
	            </check>
	            <check status="failed">
	              <context>root/indirectObjects[285](22 0)/directObject[0]/metadata[0](21 0 obj PDMetadata)/XMPPackage[0]/Properties[21](http://ns.adobe.com/xap/1.0/t/pg/ - xmpTPg:SwatchGroups)</context>
	              <errorMessage>XMP property does not correspond to type null</errorMessage>
	            </check>
	          </rule>
	        </details>
	      </validationReport>
	      <duration start="1796209501718" finish="1796209533710">00:00:31.992</duration>
	    </job>
	  </jobs>
	  <batchSummary totalJobs="1" failedToParse="0" encrypted="0" outOfMemory="0" veraExceptions="0">
	    <validationReports compliant="0" nonCompliant="1" failedJobs="0">1</validationReports>
	    <featureReports failedJobs="0">0</featureReports>
	    <repairReports failedJobs="0">0</repairReports>
	    <duration start="1796209501476" finish="1796209533820">00:00:32.344</duration>
	  </batchSummary>
	</report>
	
	MIME type (:unav) with version (:unav) is not supported.


------------------
Notes on the error
------------------




------------------------------
Related errors by source files
------------------------------

::

	jhove:	Invalid character in hex string
	JHOVE:	Invalid indirect destination - referenced object '
	JHOVE:	Invalid name tree
	jhove:	Lexical error
	veraPDF:	XMP property does not correspond to type
	veraPDF:	XMP property does not correspond to type null
	veraPDF:	XMP property is either not predefined, or is not defined in any XMP extension schema

Notice: any operation suggested on this page should be carefully considered before use, as this article is in continuous development. Data is available at https://github.com/Digital-Preservation-Finland/knowledge-base.
