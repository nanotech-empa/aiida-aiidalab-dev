# Prompt for Porting Another Chat

## Command Trigger

When the `aiida-aiidalab-dev` skill is installed, say:

> update live memory

If the skill is unavailable or the command is not recognized, paste the full
instruction below.

Paste the following into another chat after the living-memory framework has
been merged. The receiving chat should act on the prompt by updating memory; it
should not merely acknowledge or restate the instructions.

> We maintain a central living memory for our AiiDA/AiiDAlab development work
> in the repository `nanotech-empa/aiida-aiidalab-dev`, under
> `aiida-aiidalab-dev/memory/`.
>
> Your task in this chat is to update that memory from the full conversation,
> not just acknowledge these instructions. Please inspect `memory/README.md`,
> `memory/SESSION_TEMPLATE.md`, and all existing topic files relevant to this
> entire chat. Then curate the durable knowledge from the full conversation into
> the shared living memory.
>
> You may read and update the whole living memory. Categories are navigation
> aids, not ownership boundaries. Update every affected topic and add
> cross-links when the work connects multiple repositories or scientific areas.
>
> Preserve:
> - verified facts and their verification dates;
> - decisions and their rationale;
> - repository, issue, PR, release, and commit links;
> - compatibility targets;
> - scientific assumptions and limitations;
> - implementation details and repository ownership;
> - important tests and validation evidence;
> - failures that explain later design choices;
> - superseded approaches;
> - concrete open follow-ups.
>
> Do not copy the chat transcript verbatim. Distinguish verified facts from
> hypotheses and unresolved questions.
>
> If this chat was imported before, add only durable information that is new,
> corrected, superseded, or newly verified. Do not duplicate existing entries.
>
> Re-check mutable state before recording it as current, including PR status,
> branch heads, releases, installed versions, configured AiiDA codes, remote
> files, and scheduler resources.
>
> Do not store local AiiDA PKs as durable references. Use AiiDA UUIDs where
> provenance examples are important. Do not store credentials, tokens, private
> keys, or secrets.
>
> If any material does not fit an existing category, propose the new category,
> explain why existing topics are insufficient, and ask for my approval before
> creating it.
>
> Before editing, inspect the local repository worktree and synchronize with the
> latest intended memory branch. Preserve unrelated changes and avoid
> overwriting updates imported from other chats. Use a focused branch such as
> `docs/memory-<topic>` when appropriate.
>
> Follow `memory/SESSION_TEMPLATE.md`. At the end, show me:
> 1. which topic files were updated;
> 2. the important knowledge imported;
> 3. any proposed new categories;
> 4. validation results;
> 5. the resulting diff or a concise diff summary.
>
> Do not commit or push until I have reviewed the proposed memory update, unless
> I explicitly authorize publication.

Import chats sequentially when they share a single checkout. Merge or otherwise
integrate one memory update before starting another, so two chats do not
silently overwrite each other's work.

For an explicitly requested cross-chat closing pass, list the accessible
conversations/reports and coverage limits. Deduplicate resumed segments and
exclude automatic-review threads, internal reasoning and secrets. Check the
installed skill against fetched source hashes; an installed copy need not have
`.git`. Keep unpublished scientific/app candidates and their next actions
explicit. Preparing or installing a local memory draft does not publish it;
report the remote branch/merge status before calling chats safe to archive.
