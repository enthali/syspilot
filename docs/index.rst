Syspilot
========

Syspilot gives AI collaborators a traceable product model and durable process
state. Needs describe why the product exists and what it must do, realized
artifacts supply the implementation, and Contract Documents keep intent,
ownership, evidence, and current responsibility visible while work progresses.

You adopt Syspilot by choosing a **Flight Profile** — a self-contained package
of role cards, Contracts, skills, and optional ontology: ``tool-dev`` for
Sphinx-Needs specification-driven development, ``generic`` for ontology-free
Contract-Driven Development, or your own profile. The product specification
keeps shared Core rules separate from the shipped profiles; Syspilot's own
working Actors and Contracts are project artifacts, not the profile copies
installed into another project.

Eight roles contribute through distinct areas of authority. Setup puts root
Actors in the main checkout, ``Research@Lab`` in its own worktree, and an
execution crew in ``Crew1``. They do
not follow one fixed relay. The included, open artifacts in a Contract determine
which owner can make the next useful move, while the Contract always names
exactly one currently responsible actor.

Start with :doc:`getting-started` for installation, :doc:`product-model` for
the big picture, :doc:`change-contract` for the process in motion,
:doc:`customization` for project tailoring, or :doc:`operations` for builds
and maintenance.


User Guides
-----------

.. toctree::
   :maxdepth: 1
   :caption: User Guides

   getting-started
   profiles
   product-model
   methodology
   change-contract
   branching
   customization
   actor-skills
   operations
   upgrade
   coding-guidelines
   contract-statistics


Syspilot Actors & Processes
---------------------------

How Syspilot itself works as a project: its working roles, its processes and
Contract templates, and the ontology behind them.

.. toctree::
   :maxdepth: 2
   :caption: SYSPILOT

   Syspilot Actors/index
   Syspilot Contracts/index
   Syspilot Ontology <Syspilot Ontology/ontology>


Specification & Traceability
----------------------------

.. toctree::
   :maxdepth: 2
   :caption: Specification & Traceability

   Syspilot Specification <syspilot/index>
   traceability/index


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
   experiences/design-review-before-code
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
