#!/bin/bash#!/bin/bash

# Installer per Albert Terminal Plugin# Script di installazione per Albert Terminal Command Executor Plugin

# Autore: User | Data: 14 ottobre 2025# Autore: User

# Data: 14 ottobre 2025

set -e

set -e

# Colori

GREEN='\033[0;32m'echo "================================================"

YELLOW='\033[1;33m'echo " Albert Terminal Command Executor - Installer"

RED='\033[0;31m'echo "================================================"

BLUE='\033[0;34m'echo ""

NC='\033[0m'

# Colori per output

echo ""GREEN='\033[0;32m'

echo -e "${BLUE}╔═══════════════════════════════════════╗${NC}"YELLOW='\033[1;33m'

echo -e "${BLUE}║   Albert Terminal Plugin Installer   ║${NC}"RED='\033[0;31m'

echo -e "${BLUE}╚═══════════════════════════════════════╝${NC}"NC='\033[0m' # No Color

echo ""

# Directory di installazione

# DirectoryALBERT_PLUGINS_DIR="$HOME/.local/share/albert/python/plugins"

PLUGIN_DIR="$HOME/.local/share/albert/python/plugins/albert-terminal-plugin"PLUGIN_NAME="albert-terminal-plugin"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"PLUGIN_DIR="$ALBERT_PLUGINS_DIR/$PLUGIN_NAME"



# Check Albert# Controlla se Albert è installato

echo -e "${YELLOW}[1/4]${NC} Verifica Albert..."echo -e "${YELLOW}[1/5]${NC} Verifica installazione Albert..."

if ! command -v albert &> /dev/null; thenif ! command -v albert &> /dev/null; then

    echo -e "${RED}✗ Albert non trovato!${NC}"    echo -e "${RED}✗ Albert non trovato!${NC}"

    echo "Installa Albert: https://albertlauncher.github.io"    echo "Installa Albert prima di procedere:"

    exit 1    echo "  Ubuntu/Debian: sudo apt install albert"

fi    echo "  Arch: sudo pacman -S albert"

echo -e "${GREEN}✓${NC} Albert trovato"    echo "  Oppure: https://albertlauncher.github.io/installing/"

    exit 1

# Check Pythonfi

echo -e "${YELLOW}[2/4]${NC} Verifica Python..."echo -e "${GREEN}✓ Albert trovato${NC}"

if ! command -v python3 &> /dev/null; then

    echo -e "${RED}✗ Python3 non trovato!${NC}"# Verifica supporto Python

    exit 1echo -e "${YELLOW}[2/5]${NC} Verifica supporto Python in Albert..."

fiALBERT_VERSION=$(albert --version 2>&1 | head -n1)

echo -e "${GREEN}✓${NC} Python3 disponibile"echo "  Versione: $ALBERT_VERSION"



# Installazione# Controlla che Python sia disponibile

echo -e "${YELLOW}[3/4]${NC} Installazione plugin..."if ! command -v python3 &> /dev/null; then

    echo -e "${RED}✗ Python3 non trovato!${NC}"

# Backup se esiste già    exit 1

if [ -d "$PLUGIN_DIR" ]; thenfi

    BACKUP_DIR="${PLUGIN_DIR}.backup.$(date +%Y%m%d_%H%M%S)"echo -e "${GREEN}✓ Python3 disponibile${NC}"

    echo -e "  ${YELLOW}→${NC} Backup esistente in: $BACKUP_DIR"

    mv "$PLUGIN_DIR" "$BACKUP_DIR"# Crea directory plugin se non esiste

fiecho -e "${YELLOW}[3/5]${NC} Creazione directory plugin..."

mkdir -p "$ALBERT_PLUGINS_DIR"

# Crea directory e copiaecho -e "${GREEN}✓ Directory creata: $ALBERT_PLUGINS_DIR${NC}"

mkdir -p "$(dirname "$PLUGIN_DIR")"

cp -r "$SCRIPT_DIR" "$PLUGIN_DIR"# Copia o crea symlink

echo -e "${GREEN}✓${NC} Plugin installato in: $PLUGIN_DIR"echo -e "${YELLOW}[4/5]${NC} Installazione plugin..."



# Crea file alias se non esiste# Determina la directory corrente dello script

ALIAS_FILE="$HOME/.config/albert/terminal-aliases.json"SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

if [ ! -f "$ALIAS_FILE" ]; then

    echo -e "${YELLOW}[4/4]${NC} Creazione file alias predefinito..."if [ -d "$PLUGIN_DIR" ]; then

    mkdir -p "$(dirname "$ALIAS_FILE")"    echo -e "${YELLOW}⚠ Plugin già esistente. Vuoi sovrascriverlo? (s/n)${NC}"

    cat > "$ALIAS_FILE" << 'EOF'    read -r response

{    if [[ "$response" =~ ^([sS][iI]|[sS])$ ]]; then

  "edit-aliases": "nano ~/.config/albert/terminal-aliases.json",        rm -rf "$PLUGIN_DIR"

  "update": "sudo apt update && sudo apt upgrade -y",        echo -e "${GREEN}✓ Plugin precedente rimosso${NC}"

  "ll": "ls -lah --color=auto",    else

  "ports": "sudo netstat -tulpn | grep LISTEN",        echo -e "${YELLOW}Installazione annullata${NC}"

  "myip": "curl ifconfig.me",        exit 0

  "reload": "pkill albert && albert &"    fi

}fi

EOF

    echo -e "${GREEN}✓${NC} Alias predefiniti creati in: $ALIAS_FILE"# Chiedi se creare un symlink (utile per sviluppo) o copiare

elseecho ""

    echo -e "${YELLOW}[4/4]${NC} File alias già esistente"echo "Scegli modalità di installazione:"

    echo -e "${GREEN}✓${NC} Mantenuto: $ALIAS_FILE"echo "  1) Copia (consigliato per uso normale)"

fiecho "  2) Symlink (consigliato per sviluppo)"

read -r -p "Scelta [1]: " install_mode

# Riavvio Albertinstall_mode=${install_mode:-1}

echo ""

echo -e "${YELLOW}Riavvio Albert...${NC}"if [ "$install_mode" = "2" ]; then

pkill albert 2>/dev/null || true    ln -s "$SCRIPT_DIR" "$PLUGIN_DIR"

sleep 1    echo -e "${GREEN}✓ Symlink creato: $PLUGIN_DIR -> $SCRIPT_DIR${NC}"

albert &else

sleep 2    cp -r "$SCRIPT_DIR" "$PLUGIN_DIR"

    echo -e "${GREEN}✓ Plugin copiato in: $PLUGIN_DIR${NC}"

# Conclusionefi

echo ""

echo -e "${GREEN}╔═══════════════════════════════════════╗${NC}"# Verifica dipendenze opzionali

echo -e "${GREEN}║     ✓ Installazione Completata!      ║${NC}"echo -e "${YELLOW}[5/5]${NC} Verifica dipendenze opzionali..."

echo -e "${GREEN}╚═══════════════════════════════════════╝${NC}"

echo ""# Controlla terminal emulator

echo -e "${BLUE}Prossimi passi:${NC}"TERMINALS=("gnome-terminal" "konsole" "xterm" "alacritty" "kitty" "xfce4-terminal" "tilix")

echo "  1. Apri Albert (Alt+Space)"FOUND_TERMINAL=""

echo "  2. Vai in Impostazioni → Extensions"for term in "${TERMINALS[@]}"; do

echo "  3. Cerca 'Terminal' e attivalo"    if command -v "$term" &> /dev/null; then

echo "  4. Prova: cmd ls"        FOUND_TERMINAL="$term"

echo "  5. Gestisci alias: cmd edit-aliases"        break

echo ""    fi

echo -e "${YELLOW}Documentazione:${NC} $(dirname "$PLUGIN_DIR")/albert-terminal-plugin/README.md"done

echo ""

if [ -n "$FOUND_TERMINAL" ]; then
    echo -e "${GREEN}✓ Terminal emulator trovato: $FOUND_TERMINAL${NC}"
else
    echo -e "${YELLOW}⚠ Nessun terminal emulator trovato${NC}"
    echo "  Installa uno di questi: gnome-terminal, konsole, xterm"
fi

# Controlla xclip/wl-clipboard
if command -v xclip &> /dev/null || command -v wl-copy &> /dev/null; then
    echo -e "${GREEN}✓ Supporto clipboard disponibile${NC}"
else
    echo -e "${YELLOW}⚠ xclip/wl-clipboard non trovato (opzionale)${NC}"
    echo "  Per abilitare la funzione copia, installa:"
    echo "    sudo apt install xclip (X11)"
    echo "    sudo apt install wl-clipboard (Wayland)"
fi

# Controlla notify-send
if command -v notify-send &> /dev/null; then
    echo -e "${GREEN}✓ notify-send disponibile${NC}"
else
    echo -e "${YELLOW}⚠ notify-send non trovato (opzionale)${NC}"
    echo "  sudo apt install libnotify-bin"
fi

echo ""
echo -e "${GREEN}================================================${NC}"
echo -e "${GREEN}✓ Installazione completata!${NC}"
echo -e "${GREEN}================================================${NC}"
echo ""
echo "Prossimi passi:"
echo ""
echo "1. Riavvia Albert:"
echo "   killall albert && albert &"
echo ""
echo "2. Apri le impostazioni di Albert (Alt+Comma o icona ingranaggio)"
echo ""
echo "3. Vai su 'Plugins' o 'Extensions'"
echo ""
echo "4. Cerca 'Terminal Command Executor' e attivalo"
echo ""
echo "5. Configura il trigger (default: '> ')"
echo ""
echo "6. Prova il plugin:"
echo "   - Apri Albert (Alt+Space)"
echo "   - Digita: > ls -la"
echo "   - Premi Invio"
echo ""
echo "Per maggiori informazioni, leggi il README.md"
echo ""

# Chiedi se riavviare Albert
echo -e "${YELLOW}Vuoi riavviare Albert ora? (s/n)${NC}"
read -r restart_response
if [[ "$restart_response" =~ ^([sS][iI]|[sS])$ ]]; then
    echo "Riavvio Albert..."
    killall albert 2>/dev/null || true
    sleep 1
    albert &
    echo -e "${GREEN}✓ Albert riavviato${NC}"
    echo ""
    echo "Apri le impostazioni e attiva il plugin!"
fi

echo ""
echo -e "${GREEN}Buon utilizzo! 🚀${NC}"
