# Architecture

```mermaid
flowchart LR
    Android --> Termux
    Termux --> Boot[Termux:Boot]
    Boot --> Debian[Debian / proot-distro]
    Debian --> Hermes[Hermes Agent]
    Hermes --> Telegram
    Debian --> Monitors[Read-only scripts]
    Monitors --> Reports[Reports and alerts]
    Monitors --> Backups[Local backups]
```

The phone remains Android. Termux provides the shell, Termux:Boot starts a tested launcher, Debian supplies a predictable userland, and Hermes provides the agent and Gateway. The public scripts are separate templates and do not read a private Hermes home directory.

The Gateway may run manually or through an external Android launch chain; this project does not require systemd.
