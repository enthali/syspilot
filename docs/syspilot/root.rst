Graph Root
==========

The single entry point of the Syspilot product specification. Follow
``tracked_by`` backlinks through each Product Area to its Stories. The areas
organize the specification; they do not define runtime modules or profile
inheritance. A small or flat project uses a single ``AREA_CORE`` node between its Root
and Stories.

.. root:: syspilot
   :id: ROOT_SYSPILOT
   :status: approved

   Anchor node for the Syspilot specification graph.

.. area:: Core
   :id: AREA_CORE
   :status: approved
   :tracked_by: ROOT_SYSPILOT

   Product rules shared by profiles, including the Bootstrap and package
   interfaces and the shared Actor and Contract method.

.. area:: Tool Development
   :id: AREA_TOOL_DEV
   :status: approved
   :tracked_by: ROOT_SYSPILOT

   The ``tool-dev`` Flight Profile, its Setup continuation, and its
   specification-driven tooling.

.. area:: Generic
   :id: AREA_GENERIC
   :status: approved
   :tracked_by: ROOT_SYSPILOT

   The ``generic`` Flight Profile and its ontology-free workflows.

Syspilot's own working role cards, Contracts, and publication procedures
remain project artifacts. They are not additional product areas or package
inputs.
