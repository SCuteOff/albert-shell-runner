"""
Albert Terminal Command Plugin
Esegue comandi direttamente dal launcher Albert nel terminal predefinito.

Autore: User
Data: 14 ottobre 2025
Versione API: 4.0 (Albert 0.24+)
"""

from albert import *
import subprocess
import json
import os

md_iid = "4.0"
md_version = "1.0"
md_name = "Terminal"
md_description = "Esegui comandi shell direttamente da Albert"
md_license = "MIT"
md_url = "https://github.com/yourusername/albert-terminal-plugin"
md_authors = "@yourusername"


class Plugin(PluginInstance, TriggerQueryHandler):
    """Plugin per eseguire comandi terminal da Albert"""
    
    def __init__(self):
        PluginInstance.__init__(self)
        TriggerQueryHandler.__init__(self)
        self.terminal = self._find_terminal()
        self.config_file = os.path.expanduser("~/.config/albert/terminal-aliases.json")
        self.aliases = self._load_aliases()
        
        # Alias speciale per editare il file di configurazione
        self.aliases['edit-aliases'] = f'nano {self.config_file}'
    
    def _load_aliases(self):
        """Carica gli alias dal file di configurazione"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    return json.load(f)
            except:
                pass
        return {}
    
    def _save_aliases(self):
        """Salva gli alias nel file di configurazione"""
        try:
            os.makedirs(os.path.dirname(self.config_file), exist_ok=True)
            # Rimuovi l'alias speciale prima di salvare
            aliases_to_save = {k: v for k, v in self.aliases.items() if k != 'edit-aliases'}
            with open(self.config_file, 'w') as f:
                json.dump(aliases_to_save, f, indent=2)
            return True
        except Exception as e:
            print(f"Errore nel salvataggio degli alias: {e}")
            return False
    
    def id(self):
        return __name__
    
    def name(self):
        return md_name
    
    def description(self):
        return md_description
    
    def defaultTrigger(self):
        return 'cmd '
    
    def synopsis(self, *args):
        return "<comando da eseguire>"
    
    def configWidget(self):
        """Crea il widget di configurazione - Solo visualizzazione"""
        # Prepara la lista degli alias (escludi edit-aliases dalla visualizzazione)
        alias_items = []
        for alias, cmd in sorted(self.aliases.items()):
            if alias != 'edit-aliases':
                alias_items.append(f"  <b>{alias}</b> → {cmd}")
        
        if not alias_items:
            alias_list = "<i>Nessun alias configurato</i>"
        else:
            alias_list = "<br>".join(alias_items)
        
        return [
            {
                'type': 'label',
                'text': '<h2>📋 Alias Configurati</h2>',
            },
            {
                'type': 'label',
                'text': f'<div style="background: #f5f5f5; padding: 15px; border-radius: 8px; border-left: 4px solid #4CAF50;">{alias_list}</div>',
                'widget_properties': {'wordWrap': True}
            },
            {
                'type': 'label',
                'text': '<hr style="margin: 20px 0;">',
            },
            {
                'type': 'label',
                'text': '<h2>✏️ Modifica Alias</h2>',
            },
            {
                'type': 'label',
                'text': '<p><b>💡 Usa l\'alias speciale per editare la configurazione:</b></p>',
                'widget_properties': {'wordWrap': True}
            },
            {
                'type': 'label',
                'text': '<pre style="background: #2d2d2d; color: #0f0; padding: 15px; border-radius: 5px; font-size: 14px;">cmd edit-aliases</pre>',
            },
            {
                'type': 'label',
                'text': '<p>Questo comando aprirà nano per modificare il file JSON.<br>Dopo aver salvato (Ctrl+O, Invio, Ctrl+X), riavvia Albert.</p>',
                'widget_properties': {'wordWrap': True}
            },
            {
                'type': 'label',
                'text': '<hr style="margin: 20px 0;">',
            },
            {
                'type': 'label',
                'text': '<h3>📝 Formato JSON</h3>',
            },
            {
                'type': 'label',
                'text': '<pre style="background: #f0f0f0; padding: 10px; border-radius: 5px;">{\n  "update": "sudo apt update && apt upgrade -y",\n  "ll": "ls -lah --color=auto",\n  "myip": "curl ifconfig.me",\n  "gs": "git status"\n}</pre>',
            },
            {
                'type': 'label',
                'text': '<hr style="margin: 20px 0;">',
            },
            {
                'type': 'label',
                'text': f'<p style="color: #666;"><small>📄 File: <code>{self.config_file}</code><br>🔄 Riavvia Albert dopo le modifiche</small></p>',
                'widget_properties': {'wordWrap': True}
            }
        ]
    
    def _find_terminal(self):
        """Trova il terminal disponibile"""
        terminals = [
            ('ptyxis', ['--', 'bash', '-c']),
            ('gnome-terminal', ['--', 'bash', '-c']),
            ('konsole', ['-e', 'bash', '-c']),
            ('xterm', ['-e', 'bash', '-c']),
        ]
        
        for term, args in terminals:
            try:
                result = subprocess.run(['which', term], capture_output=True, timeout=1)
                if result.returncode == 0:
                    return (term, args)
            except:
                pass
        
        return ('xterm', ['-e', 'bash', '-c'])
    
    def handleTriggerQuery(self, query):
        """Gestisce la query"""
        cmd = query.string.strip()
        
        if not cmd:
            # Mostra help con l'alias speciale evidenziato
            query.add(StandardItem(
                id="help",
                text="Digita un comando shell o un alias",
                subtext=f"💡 Alias speciali: edit-aliases | Alias disponibili: {', '.join([a for a in self.aliases.keys() if a != 'edit-aliases'])}" if len(self.aliases) > 1 else "💡 Usa 'cmd edit-aliases' per configurare"
            ))
            return
        
        # Controlla se è un alias
        actual_cmd = self.aliases.get(cmd, cmd)
        is_alias = cmd in self.aliases
        
        action = Action(
            "run",
            "Esegui nel terminal",
            lambda c=actual_cmd: self._run(c)
        )
        
        query.add(StandardItem(
            id=f"run_{cmd}",
            text=f"Esegui: {actual_cmd}" + (" 🔖" if is_alias else ""),
            subtext=f"Apre {self.terminal[0]} ed esegue il comando" + (f" | Alias: {cmd}" if is_alias else ""),
            actions=[action]
        ))
    
    def _run(self, command):
        """Esegue il comando"""
        try:
            term, args = self.terminal
            full_cmd = f"cd ~; {command}; echo ''; read -p 'Premi Invio per chiudere...'"
            subprocess.Popen(
                [term] + args + [full_cmd],
                cwd=os.path.expanduser("~"),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except:
            pass
