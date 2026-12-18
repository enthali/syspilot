Syspilot
========

Syspilot gives AI collaborators a traceable product model and durable process
state. Needs describe why the product exists and what it must do, realized
artifacts supply the implementation, and Contract Documents keep intent,
ownership, evidence, and current responsibility visible while work progresses.
The product specification groups shared Core rules and the two shipped Flight
Profiles separately; Syspilot's own working Actors and Contracts are project
artifacts, not the profile copies installed into another project.

.. note::

    Pristine Setup uses two Contracts from the release you choose: Core
    Bootstrap (``profiles/bootstrap.md``) prepares Admin and lets you select one
    **Flight Profile** (``tool-dev`` for Sphinx-Needs SDD, or
    ``generic`` for ontology-free Contract-Driven Development), and the
    profile's Admin Setup installs and verifies the project. Start with
    :doc:`getting-started` for installation, and see :doc:`operations` for the
    distinction between reported Setup runs and demonstrated scenario coverage.

Eight roles contribute through distinct areas of authority. Setup puts root
Actors in the main checkout and an execution crew in the ``Crew1`` worktree.
They do
not follow one fixed relay. The included, open artifacts in a Contract determine
which owner can make the next useful move, while the Contract always names
exactly one currently responsible actor.

Start with :doc:`product-model` for the big picture, :doc:`change-contract` for
the process in motion, :doc:`customization` for project tailoring, or
:doc:`operations` for builds and maintenance.


Syspilot Actors & Processes
---------------------------

.. toctree::
   :maxdepth: 2
   :caption: SYSPILOT

   Syspilot Specification <syspilot/index>
   Syspilot Actors/index
   Syspilot Contracts/index
   Syspilot Ontology <Syspilot Ontology/ontology>


Traceability
------------

.. toctree::
   :maxdepth: 2
   :caption: Traceability

   traceability/index


User Guides
-----------

.. toctree::
   :maxdepth: 1
   :caption: User Guides

   getting-started
   product-model
   change-contract
   coding-guidelines
   contract-statistics
   customization
   operations
   upgrade
   methodology
   branching


Reference
---------

.. toctree::
   :maxdepth: 1
   :caption: Reference

   releasenotes
   namingconventions


Field Notes
-----------

.. toctree::
   :maxdepth: 1
   :caption: Field Notes

   experiences/index
   experiences/research-probe-before-change
   experiences/north-star-workflow-less-actors
   experiences/beyond-agent-memory
   experiences/auto-agent-messaging
   experiences/case-study-self-optimizing-agents
   experiences/customizing-agents-without-forking
   experiences/self-learning-agents
   experiences/lean-personas-rich-skills
   experiences/which-model-runs-syspilot


Indices
-------

* :ref:`genindex`
* :ref:`search`
