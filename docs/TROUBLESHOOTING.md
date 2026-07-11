# Troubleshooting

## Gateway does not start

Check the Debian launcher manually, inspect only local generic errors, and verify that the environment is complete. Do not assume systemd exists.

## Telegram does not respond

Check the local bot configuration and allowlist. Never paste a token into a chat, Issue or Pull Request. A Gateway restart may be required after a configuration change.

## Battery data is missing

Check Termux:API permissions and the command path. Reports should remain useful when the sensor is temporarily unavailable.

## TCP checks fail

Confirm that local `servers.example.json` has real values only on the device. Check DNS, TCP reachability and timeout. Do not publish those values.

## Backup is stale

Check the private backup directory and the local clock. A read-only status command should not create or delete an archive.
