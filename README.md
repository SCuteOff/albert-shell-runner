# Albert Terminal Plugin

Esegui comandi shell dal launcher Albert. Supporta alias personalizzati e un alias speciale per modificare gli alias.

## Installazione

1. Copia la cartella nel path dei plugin di Albert:

```bash
cp -r albert-terminal-plugin ~/.local/share/albert/python/plugins/
```

2. Riavvia Albert:

```bash
pkill albert && albert &
```

Oppure esegui lo script di installazione (se presente):

```bash
./install.sh
```

## Uso veloce

- Esegui un comando: `cmd <comando>` (apre il terminale e lo esegue nella tua HOME)
- Modifica gli alias: `cmd edit-aliases` (apre l'editor sul file degli alias)
- File alias: `~/.config/albert/terminal-aliases.json`

Esempi:

```bash
cmd ls -la
cmd htop
cmd edit-aliases
```

## Terminal supportati

Ptyxis (GNOME Console), gnome-terminal, konsole, xterm (in quest'ordine di priorità).

## Contribuire

PR benvenute. Vedi `CONTRIBUTING.md` per le linee guida.

## Licenza

MIT
