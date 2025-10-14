# 🚀 Albert Terminal Plugin# 🚀 Albert Terminal Command Plugin - Documentazione



**Esegui comandi shell direttamente dal launcher Albert con supporto per alias personalizzati.**## ✨ Caratteristiche



<div align="center">- **Esecuzione diretta**: Digita `cmd <comando>` e premi Invio per eseguire comandi shell

- **Sistema alias**: Crea scorciatoie per i tuoi comandi preferiti

![Version](https://img.shields.io/badge/version-1.0-blue.svg)- **Editor integrato**: Usa `cmd edit-aliases` per modificare gli alias con nano

![License](https://img.shields.io/badge/license-MIT-green.svg)- **Zero warning**: Versione pulita e ottimizzata senza messaggi di errore

![Python](https://img.shields.io/badge/python-3.8+-yellow.svg)- **HOME directory**: Tutti i comandi partono dalla tua cartella home

![Albert](https://img.shields.io/badge/albert-0.24+-orange.svg)- **Terminal Ptyxis**: Usa automaticamente GNOME Console (Ptyxis) se disponibile



</div>## 📦 Installazione



---1. Copia la cartella del plugin:

```bash

## ✨ Caratteristichecp -r albert-terminal-plugin ~/.local/share/albert/python/plugins/

```

- 🎯 **Esecuzione Immediata** - Digita `cmd <comando>` e il comando viene eseguito istantaneamente nel terminal

- 📁 **Home Directory** - Tutti i comandi partono automaticamente dalla tua cartella home2. Riavvia Albert:

- 🔖 **Sistema Alias** - Crea scorciatoie per i tuoi comandi più usati```bash

- ✏️ **Editor Integrato** - Modifica gli alias con un semplice comando (`cmd edit-aliases`)pkill albert && albert &

- 🪶 **Zero Dipendenze** - Nessuna libreria esterna richiesta```

- ⚡ **Zero Warning** - Codice pulito e ottimizzato

- 🖥️ **Multi-Terminal** - Supporto automatico per Ptyxis, GNOME Terminal, Konsole, xterm3. Abilita il plugin:

   - Apri Albert (Alt+Space)

---   - Vai su Impostazioni → Extensions

   - Cerca "Terminal Command Executor"

## 📦 Installazione   - Attiva il plugin



### Installazione Automatica## 🎯 Utilizzo



```bash### Comandi Base

# Clona o scarica il repository

git clone https://github.com/yourusername/albert-terminal-plugin.git```bash

cd albert-terminal-plugincmd ls                    # Esegue ls nella home directory

cmd pwd                   # Mostra la directory corrente

# Esegui lo script di installazionecmd htop                  # Apre htop nel terminal

chmod +x install.sh```

./install.sh

```### Alias Speciale: Edit Configuration



### Installazione ManualeL'alias **più importante** per gestire tutti gli altri:



```bash```bash

# Copia la cartella del plugincmd edit-aliases

mkdir -p ~/.local/share/albert/python/plugins/```

cp -r albert-terminal-plugin ~/.local/share/albert/python/plugins/

Questo comando:

# Riavvia Albert1. ✏️ Apre nano con il file JSON degli alias

pkill albert && albert &2. 💾 Ti permette di modificare/aggiungere/rimuovere alias

```3. 🔄 Dopo aver salvato (Ctrl+O, Invio, Ctrl+X), riavvia Albert



### Attivazione## 📝 Gestione Alias



1. Apri Albert (solitamente `Alt+Space`)### Formato File JSON

2. Vai su **Impostazioni** → **Extensions**

3. Cerca **"Terminal"**Il file degli alias si trova in: `~/.config/albert/terminal-aliases.json`

4. Attiva il plugin ✅

Formato:

---```json

{

## 🎯 Utilizzo Base  "alias-name": "comando da eseguire",

  "ll": "ls -lah --color=auto",

### Eseguire Comandi  "update": "sudo apt update && apt upgrade -y"

}

Apri Albert e digita `cmd` seguito dal comando:```



```bash### Esempi di Alias Utili

cmd ls -la           # Lista file dettagliata

cmd htop             # Apri htop```json

cmd git status       # Controlla lo stato git{

cmd python script.py # Esegui uno script Python  "update": "sudo apt update && apt upgrade -y",

```  "ll": "ls -lah --color=auto",

  "ports": "sudo netstat -tulpn | grep LISTEN",

**Il terminal si aprirà automaticamente ed eseguirà il comando nella tua HOME directory.**  "myip": "curl ifconfig.me",

  "gs": "git status",

---  "gp": "git pull",

  "top10": "du -h --max-depth=1 | sort -hr | head -10",

## 📝 Sistema Alias  "reload": "pkill albert && albert &"

}

Gli alias ti permettono di creare scorciatoie per i comandi che usi più spesso.```



### L'Alias Speciale: `edit-aliases`### Workflow per Modificare Alias



Il modo più semplice per gestire i tuoi alias:1. **Apri l'editor**:

   ```bash

```bash   cmd edit-aliases

cmd edit-aliases   ```

```

2. **Modifica il JSON** (con nano):

Questo comando aprirà **nano** con il file JSON degli alias. Puoi:   ```json

- ✏️ Aggiungere nuovi alias   {

- 🔄 Modificare alias esistenti     "nuovo-alias": "comando da eseguire"

- 🗑️ Eliminare alias non più necessari   }

   ```

**Dopo le modifiche:**

1. Salva: `Ctrl+O` → `Invio`3. **Salva e esci**:

2. Esci: `Ctrl+X`   - `Ctrl+O` → Salva

3. Riavvia Albert: `pkill albert && albert &`   - `Invio` → Conferma nome file

   - `Ctrl+X` → Esci da nano

### Formato File Alias

4. **Riavvia Albert**:

Il file degli alias si trova in: `~/.config/albert/terminal-aliases.json`   ```bash

   pkill albert && albert &

**Struttura JSON:**   ```

   

```json   Oppure usa l'alias:

{   ```bash

  "alias-name": "comando completo da eseguire",   cmd reload

  "altro-alias": "altro comando"   ```

}

```## 🎨 Interfaccia Configurazione



### 📚 Esempi di Alias UtiliQuando apri le impostazioni del plugin in Albert, vedrai:



#### Per Sviluppatori- **📋 Alias Configurati**: Lista di tutti gli alias attivi

- **✏️ Modifica Alias**: Istruzioni per usare `cmd edit-aliases`

```json- **📝 Formato JSON**: Esempio di come strutturare gli alias

{- **📄 Path del file**: Percorso esatto del file di configurazione

  "edit-aliases": "nano ~/.config/albert/terminal-aliases.json",

  "gs": "git status",Tutto è **solo visualizzazione** - nessuna GUI interattiva che causa warning!

  "gp": "git pull",

  "gc": "git commit -m",## 🔧 Dettagli Tecnici

  "gd": "git diff",

  "gl": "git log --oneline --graph --decorate --all",### API Version

  "npm-dev": "npm run dev",- **Albert API**: 4.0

  "npm-build": "npm run build",- **Python**: 3.8+

  "pytest": "python -m pytest -v",- **Albert**: 0.24+

  "venv": "source venv/bin/activate"

}### File Importanti

```- **Plugin**: `~/.local/share/albert/python/plugins/albert-terminal-plugin/__init__.py`

- **Alias**: `~/.config/albert/terminal-aliases.json`

#### Per Sysadmin

### Terminal Supportati (in ordine di priorità)

```json1. Ptyxis (GNOME Console) - **Predefinito**

{2. gnome-terminal

  "update": "sudo apt update && sudo apt upgrade -y",3. konsole

  "autoremove": "sudo apt autoremove -y && sudo apt autoclean",4. xterm

  "services": "systemctl list-units --type=service --state=running",

  "ports": "sudo netstat -tulpn | grep LISTEN",### Comportamento

  "disk": "df -h",- **Working Directory**: Sempre `$HOME` (`~`)

  "memory": "free -h",- **Prompt finale**: "Premi Invio per chiudere..." alla fine di ogni comando

  "cpu": "lscpu",- **Alias lookup**: Se digiti un alias esistente, viene eseguito il comando corrispondente

  "processes": "ps aux --sort=-%cpu | head -20",

  "logs": "journalctl -f"## ⚠️ Note Importanti

}

```### Limitazioni Python Plugins



#### Utilità GeneraliI plugin Python di Albert **NON supportano**:

- ❌ Widget interattivi (button, text input)

```json- ❌ GUI complesse

{- ❌ Configurazione dinamica

  "ll": "ls -lah --color=auto",

  "myip": "curl ifconfig.me",**Soluzione adottata**:

  "reload": "pkill albert && albert &",- ✅ File JSON editabile manualmente

  "weather": "curl wttr.in",- ✅ Alias speciale `edit-aliases` per aprire nano

  "speedtest": "curl -s https://raw.githubusercontent.com/sivel/speedtest-cli/master/speedtest.py | python3 -",- ✅ Visualizzazione read-only nella configurazione

  "top10": "du -h --max-depth=1 | sort -hr | head -10"

}### Quando Riavviare Albert

```

Devi riavviare Albert dopo:

#### Alias Avanzati- ✏️ Modifiche al file JSON degli alias

- 📦 Aggiornamenti al codice del plugin

```json- 🐛 Se il plugin non si carica correttamente

{

  "backup-home": "tar -czf ~/backup-$(date +%Y%m%d).tar.gz ~/ --exclude='*.cache'",## 🐛 Troubleshooting

  "clean-docker": "docker system prune -af && docker volume prune -f",

  "monitor-net": "watch -n 1 'ss -tunap'",### Il plugin non appare in Albert

  "find-large": "find ~ -type f -size +100M -exec ls -lh {} \\; 2>/dev/null"```bash

}# Verifica che il plugin sia nella directory corretta

```ls ~/.local/share/albert/python/plugins/albert-terminal-plugin/__init__.py



---# Riavvia Albert

pkill albert && albert &

## ⚙️ Configurazione```



### Interfaccia Settings### Gli alias non funzionano

```bash

Quando apri le impostazioni del plugin in Albert, vedrai:# Verifica il file JSON

cat ~/.config/albert/terminal-aliases.json

- **📋 Alias Configurati**: Lista read-only di tutti i tuoi alias

- **💡 Istruzioni**: Come usare `cmd edit-aliases` per modificarli# Controlla la sintassi JSON

- **📝 Esempi**: Formato JSON e esempi praticipython3 -m json.tool ~/.config/albert/terminal-aliases.json

- **📄 Path**: Percorso del file di configurazione```



*Nota: La GUI è solo in visualizzazione. Per modificare gli alias usa `cmd edit-aliases`.*### Il terminal non si apre

Il plugin prova automaticamente questi terminal in ordine:

### Terminal Supportati1. ptyxis

2. gnome-terminal

Il plugin rileva automaticamente il terminal disponibile nel seguente ordine:3. konsole

4. xterm

1. **Ptyxis** (GNOME Console) - Predefinito su GNOME 46+

2. **gnome-terminal** - GNOME classicoAssicurati di averne almeno uno installato.

3. **konsole** - KDE

4. **xterm** - Fallback universale## 📊 Esempi Pratici



---### Alias per Sviluppatori



## 🔧 Dettagli Tecnici```json

{

### Requisiti  "gs": "git status",

  "gl": "git log --oneline --graph --decorate --all",

- **Albert**: v0.24 o superiore  "gd": "git diff",

- **Python**: 3.8 o superiore  "dc": "docker ps -a",

- **Sistema Operativo**: Linux (qualsiasi distribuzione)  "di": "docker images",

- **Terminal**: Almeno uno tra Ptyxis, gnome-terminal, konsole, xterm  "npm-dev": "npm run dev",

  "pip-list": "pip list --outdated"

### Architettura}

```

- **API Version**: 4.0

- **Base Classes**: `PluginInstance`, `TriggerQueryHandler`### Alias per Sysadmin

- **Trigger**: `cmd ` (con spazio finale)

- **Config File**: `~/.config/albert/terminal-aliases.json````json

{

### Comportamento  "services": "systemctl list-units --type=service --state=running",

  "memory": "free -h",

- **Working Directory**: Sempre `$HOME` (`~`)  "disk": "df -h",

- **Command Prefix**: Automatico `cd ~;` prima di ogni comando  "cpu": "lscpu",

- **Wait Prompt**: "Premi Invio per chiudere..." alla fine dell'esecuzione  "network": "ip addr show",

- **Alias Resolution**: Transparente - se l'alias esiste, viene espanso automaticamente  "processes": "ps aux --sort=-%cpu | head -20"

}

---```



## 🐛 Troubleshooting### Alias per Monitoraggio



### Il plugin non appare in Albert```json

{

**Soluzione:**  "watch-disk": "watch -n 1 df -h",

  "watch-mem": "watch -n 1 free -h",

```bash  "watch-cpu": "watch -n 1 'cat /proc/loadavg'",

# Verifica installazione  "logs": "journalctl -f",

ls ~/.local/share/albert/python/plugins/albert-terminal-plugin/__init__.py  "nginx-logs": "tail -f /var/log/nginx/access.log"

}

# Se non esiste, reinstalla```

cp -r albert-terminal-plugin ~/.local/share/albert/python/plugins/

## 🎓 Tips & Tricks

# Riavvia Albert

pkill albert && albert &### 1. Combina comandi con &&

``````json

{

### Gli alias non funzionano  "full-update": "sudo apt update && sudo apt upgrade -y && sudo apt autoremove -y"

}

**Verifica sintassi JSON:**```



```bash### 2. Usa pipe e redirection

# Visualizza il file```json

cat ~/.config/albert/terminal-aliases.json{

  "top10-files": "du -ah /home/user | sort -rh | head -10",

# Controlla validità JSON  "search-logs": "grep -r 'ERROR' /var/log/ 2>/dev/null"

python3 -m json.tool ~/.config/albert/terminal-aliases.json}

``````



**Errori comuni:**### 3. Crea alias per directory frequenti

- ❌ Virgola dopo l'ultimo elemento```json

- ❌ Apici singoli invece di doppi{

- ❌ Chiavi duplicate  "goto-project": "cd ~/Projects/myapp && ls -la",

  "goto-downloads": "cd ~/Downloads && ls -lth | head -20"

**Esempio corretto:**}

```

```json

{### 4. Alias con sudo

  "alias1": "comando1",```json

  "alias2": "comando2"{

}  "update": "sudo apt update && sudo apt upgrade -y",

```  "restart-nginx": "sudo systemctl restart nginx",

  "edit-hosts": "sudo nano /etc/hosts"

### Il terminal non si apre}

```

**Installa un terminal supportato:**

## 📜 Changelog

```bash

# Ubuntu/Debian### v1.0 - Versione Pulita (14 Ottobre 2025)

sudo apt install gnome-terminal- ✅ Rimossi tutti i warning

- ✅ Eliminata GUI interattiva problematica

# Fedora- ✅ Aggiunto alias speciale `edit-aliases`

sudo dnf install gnome-terminal- ✅ Ottimizzata visualizzazione configurazione

- ✅ Documentazione completa

# Arch- ✅ Zero dipendenze esterne

sudo pacman -S gnome-terminal- ✅ Codice pulito e commentato

```

### Versioni precedenti

### Modifiche agli alias non si applicano- v0.9: Tentativi GUI con lineedit (causava warning)

- v0.8: Implementazione tkinter editor (tkinter non disponibile)

**Devi sempre riavviare Albert dopo le modifiche:**- v0.7: Aggiunto sistema alias JSON

- v0.6: Fix working directory (HOME)

```bash- v0.5: Prima versione funzionante

pkill albert && albert &

```## 📄 Licenza



Oppure aggiungi questo alias:MIT License - Libero di modificare e distribuire



```json## 👤 Autore

{

  "reload": "pkill albert && albert &"Creato durante una sessione di sviluppo con GitHub Copilot

}
```

E poi usa: `cmd reload`

---

## 💡 Tips & Tricks

### 1. Combina Comandi con `&&`

```json
{
  "full-update": "sudo apt update && sudo apt upgrade -y && sudo apt autoremove -y"
}
```

### 2. Usa Pipe e Redirection

```json
{
  "errors": "journalctl -p 3 -xb | grep -i error",
  "bigfiles": "find ~ -type f -size +100M 2>/dev/null | sort"
}
```

### 3. Alias per Navigazione

```json
{
  "goto-projects": "cd ~/Projects && ls -la",
  "goto-downloads": "cd ~/Downloads && ls -lth | head -20"
}
```

### 4. Comandi con Sudo

```json
{
  "restart-nginx": "sudo systemctl restart nginx",
  "edit-hosts": "sudo nano /etc/hosts"
}
```

### 5. Variabili d'Ambiente

```json
{
  "check-path": "echo $PATH | tr ':' '\\n'",
  "show-env": "env | sort | less"
}
```

---

## 📚 FAQ

**Q: Posso usare alias con argomenti?**  
A: No, gli alias sono statici. Usa alias come base e aggiungi argomenti manualmente:
```bash
cmd gc "messaggio commit"  # dove gc = "git commit -m"
```

**Q: Come faccio il backup degli alias?**  
A: Copia il file JSON:
```bash
cp ~/.config/albert/terminal-aliases.json ~/alias-backup.json
```

**Q: Posso avere più file di alias?**  
A: No, il plugin usa un singolo file JSON. Ma puoi organizzare gli alias per categoria usando nomi descrittivi.

**Q: Gli alias funzionano con sudo?**  
A: Sì, ma dovrai inserire la password nel terminal che si apre.

**Q: Perso modificare il trigger da "cmd" ad altro?**  
A: Sì, modifica la funzione `defaultTrigger()` in `__init__.py` e cambia `'cmd '` con il tuo trigger preferito.

---

## 🤝 Contribuire

Contributi, issue e feature requests sono benvenuti!

1. Fork il progetto
2. Crea il tuo feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit le modifiche (`git commit -m 'Add some AmazingFeature'`)
4. Push al branch (`git push origin feature/AmazingFeature`)
5. Apri una Pull Request

---

## 📄 Licenza

Questo progetto è rilasciato sotto licenza **MIT**. Vedi il file [LICENSE](LICENSE) per i dettagli.

**In breve:** Puoi usare, modificare e distribuire liberamente questo software. 🎉

---

## 👤 Autore

Creato con ❤️ durante una sessione di sviluppo con **GitHub Copilot**.

Se trovi utile questo plugin, considera di:
- ⭐ Mettere una stella al repository
- 🐛 Segnalare bug o suggerire miglioramenti
- 📢 Condividerlo con altri utenti Albert

---

## 📝 Changelog

### v1.0.0 - 14 Ottobre 2025

✅ **Release Iniziale**
- Esecuzione comandi diretta da Albert
- Sistema alias basato su JSON
- Alias speciale `edit-aliases` per editing con nano
- Supporto multi-terminal (Ptyxis, gnome-terminal, konsole, xterm)
- Configurazione read-only in GUI
- Zero warning, codice pulito e ottimizzato
- Documentazione completa

---

<div align="center">

**[⬆ Torna su](#-albert-terminal-plugin)**

Made with 🔥 for the Albert community

</div>
