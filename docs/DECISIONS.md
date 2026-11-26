# Design decisions

## Local storage and plain web forms

Use one SQLite file and server-rendered forms. This keeps the application portable and gives the user a direct way to back up and recover records. Browser JavaScript handles interaction enhancements that need immediate feedback.

## Keep observations and later understanding linked

Investigations and reviews reference the original entries. A linked follow-up is appropriate when reasoning changes. An edit is appropriate for correcting an entry and retains the previous version.

## Calendar credentials in memory

Use read-only Google Calendar permissions and keep connection credentials in memory. The calendar must be reconnected after restarting the server. This keeps credentials out of project files and database backups.

## Delay optional AI

The Workbench starts with written prompts, examples and ordinary search. Try these with real investigations before deciding whether there is a gap that warrants an AI feature.
