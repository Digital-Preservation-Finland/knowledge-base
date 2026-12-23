Knowledge base operations
=========================

.. contents::


Create objects
--------------

New objects are generated in accordance with the latest schema. The generated objects contain @id, but relationships must be added manually, for example, to link error and analysis, the `analysis.@id` must be added to `error.analyses[]`. 

Currently, there are two tools for simple objects: ``ops/kb/new.sh`` and ``ops/kb/insert.sh``. ``new.sh`` generates specified blank (with @id) object that will need to be placed manually to the appropriate location. ``insert.sh`` will place errors, analyses and repairs of these blank objects to proper locations. Make sure error exist before analysis.

Latest schemas are in ``schemas/latest/``.

insert.sh usage
...............

::

    usage: ops/kb/insert.sh <command> [<args>]
    
    Available commands:
    
        error <validator> <error message>  Create error directory for validator and insert blank error object
        analysis <error directory>         Insert blank analysis object to error directory
        repair                             Insert blank repair object
    
    Command arguments:
    
        validator                          Validator directory in database/solutions/
        error message                      Quoted text; "Error appears"
        error directory                    Path to error object directory: database/solutions/<validator>/<error dir>


new.sh usage
............

::
	
    usage: ops/kb/new.sh <command>
    
    Generate knowledge base object with @id from the latest schema.
    
    Available commands to generate blank objects are:
    
        error
        analysis
        repair
        file
        format

