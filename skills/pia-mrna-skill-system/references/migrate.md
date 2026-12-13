# Migrate an existing skill

Inventory triggers, prerequisites, side effects, permissions and examples before editing. Work in a clean copy. Preserve the package ID, prior lock and stable guide paths. Move long examples into single-purpose guides and route each by intent. Carry safety and permission restrictions into the core. Replace machine-specific defaults with explicit inputs.

Test a normal request, a denied request and a missing dependency against both versions. Record deliberate differences. Update the version before packaging. Preserve the previous release in version control for rollback. Older lock formats may require a separate migration before the new verifier can check them.
