# Phase10 round328 retained candidates (not entered into ABox)

Source: official changelog https://code.claude.com/docs/en/changelog (version 2.1.333, no newer 2.1.334) plus fetched official doc pages.

## Rejected: covered by existing anchor / not a distinct ontology concept

- `APP_PRIVATE_KEY`, `AWS_ROLE_TO_ASSUME` (GitHub Actions uninstall secret names): secret removal sequence already modeled by `doc_action_uninstall_workflow_secret_app_removal_sequence`; no parallel leaf secret instances.
- `SSL_CERT_FILE`, `GOOGLE_APPLICATION_CREDENTIALS`, `GIT_CONFIG_GLOBAL`, `SHELLOPTS`, `GIT_WORK_TREE`, `XDG_CONFIG_HOME`, `ALLUSERSPROFILE`, `GCE_METADATA_HOST`, `FORCE_COLOR`, `KSH_OPTION_PRINT`, `REPORTTIME`, `REPORTMEMORY`, `DIRSTACKSIZE`, `BASH_ARGV0`: error/fix prose under existing Bash permission (`fix_bash_permission_variable_prefix_sandbox`), git config passthrough (`env_git_config_passthrough`), worktree redirect block (`doc_worktree_git_redirect_block`), cert trust (`env_cert_store_trust`) anchors; insufficient standalone configuration concept evidence for a parallel leaf.
- Error codes `ECONNRESET`, `EADDRINUSE`, `ECOMPROMISED`, `ENAMETOOLONG`, `ECONNREFUSED`, `EOPNOTSUPP`, `CERT_SIGNATURE_FAILURE`, `UNABLE_TO_GET_ISSUER_CERT`, `UNABLE_TO_GET_ISSUER_CERT_LOCALLY`, `TOKEN_EXPIRED`: connection/error-message fixes; not independent ontology concepts.
- CSS theme tokens (`#0A3069`, …), placeholder secrets/IDs, navigation landing prose: excluded by red line.
- PDF short-file whole-read / >10-page paging already covered by `doc_error_pdf_attachment_pages_size_password_render_dependency` and `doc_read_large_file_paging_size_boundary`.

## Admitted into ABox this round

See increment in claude_code_ontology.json merge; changelog-2.1.333 env/config concepts listed below:
`CLAUDE_CODE_MODEL_CATALOG`, `CLAUDE_CODE_ACCOUNT_UUID`, `CLAUDE_CODE_USER_EMAIL`, `CLAUDE_CODE_ORGANIZATION_UUID`, `CLAUDE_BASH_NO_LOGIN`, `OTEL_EXPORTER_OTLP_TIMEOUT`, `CLAUDE_CODE_DISABLE_LOOPED_CROSS_CERT_DROP`, `CCR_AUTO_MODE_ALLOW`/`CCR_AUTO_MODE_ENVIRONMENT`/`CCR_AUTO_MODE_SOFT_DENY`, `ANTHROPIC_UNIX_SOCKET`, `ENABLE_PROMPT_CACHING_1H_BEDROCK` (deprecated alias).
