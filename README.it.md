# sk_office: SKAI per LibreOffice

Tre estensioni di LibreOffice per [Skorpion OS](https://github.com/Endrx2008/skorpion_os): **SKAI** nella
barra laterale di Writer, Calc e Math. *English: [README.md](README.md).*

## Versioni in Skorpion OS

Skorpion OS include queste estensioni, ma ogni ISO contiene la versione pronta nel momento in cui è stata creata,
quindi quella di questo repository può essere più recente. Gli aggiornamenti arrivano in Skorpion OS con
la versione successiva; puoi anche installare tu l'ultima release in qualsiasi momento, come spiegato
qui sotto.

## Installazione

Scarica `sk-office_<versione>_all.deb` dall'[ultima release](https://github.com/Endrx2008/sk_office/releases/latest), poi:

```sh
sudo apt install ./sk-office_*_all.deb
```

Le estensioni ci sono al prossimo avvio di LibreOffice, per ogni utente (togli prima quelle aggiunte a mano nella
Gestione estensioni: vincono sul pacchetto). Altrove, scarica i file `.oxt` dall'[ultima release](https://github.com/Endrx2008/sk_office/releases/latest), poi in
LibreOffice apri **Strumenti → Gestione estensioni → Aggiungi** e selezionali. Riavvia LibreOffice; il
pannello si chiama **Assistente IA** nella barra laterale (Visualizza → Barra laterale).

| File | Per |
|---|---|
| `sk_office-writer-ai.oxt` | Writer: chat che modifica e formatta il testo, riassunto del documento |
| `sk_office-calc-ai.oxt` | Calc: chat che scrive e formatta le celle, spiegazione delle celle selezionate, un pannello delle formule |
| `sk_office-math-ai.oxt` | Math: suggerisce formule e funzioni in StarMath (converte anche il LaTeX in StarMath) |

I pannelli seguono la lingua di LibreOffice: inglese, italiano, spagnolo, francese o tedesco.

## Come funziona

SKAI non tocca mai direttamente il documento: risponde con azioni JSON, l'estensione le controlla e le
esegue tramite LibreOffice, poi una seconda risposta ti dice cosa è stato fatto davvero. Prima che SKAI
rimuova o cambi testo, celle o righe di formula esistenti, una finestra mostra le modifiche e chiede
conferma (Annulla è la scelta predefinita). Se il documento è cambiato mentre SKAI pensava, una finestra ti fa scegliere cosa tenere.

## SKAI

Le estensioni parlano con il motore di SKAI (`http://localhost:11434`). Il modello si sceglie solo in SKAI
Manager (Alt + F9): ogni estensione vi si elenca quando il suo pannello parte per la prima volta (**SKAI for
Writer**, **SKAI for Calc**, **SKAI for Math**), con un interruttore e la scelta del modello. Con la scelta
lasciata su automatico, o se il modello scelto non è più installato, si usa il modello di chat installato con
più parametri; i modelli di embedding non si usano mai per la chat. Le estensioni non hanno un selettore del
modello proprio, e una modifica in SKAI Manager vale dalla richiesta successiva. Se l'IA vi è disattivata, o
il motore non ha un modello utilizzabile, il pannello mostra **IA non disponibile**, lo stesso messaggio di tutti
gli strumenti SKAI. In Skorpion OS il motore (Colibrì) e i modelli arrivano dalla procedura guidata di SKAI.

Se SKAI_ Memory è installata (arriva con il pacchetto [`sk-notes`](https://github.com/Endrx2008/sk_notes);
poi `sudo usermod -aG skai <utente>`), ogni estensione prima cerca cosa sanno le altre app SKAI, poi tiene
una breve nota nelle sue pagine (`plugins/sk_office_writer`, `_calc`, `_math`). Senza, non cambia nulla.

## Compilazione

```sh
python3 tools/build_oxt.py          # → dist/sk_office-writer-ai.oxt, -calc-ai.oxt, -math-ai.oxt
sh tools/build_deb.sh               # → dist/sk-office_<versione>_all.deb
```

`writer/`, `calc/` e `math/` contengono ciascuna una copia del pacchetto comune `pythonpath/sk_office_ai/`
(un'estensione non può importare da un'altra): modificale tutte e tre insieme. `pythonpath/skai_memory.py` e
`sk_office_ai/skai_memory_bridge.py` sono copie da [sk_notes](https://github.com/Endrx2008/sk_notes);
`sk_office_ai/skai_settings.py` è la copia invariata di SKAI Manager (non modificarla qui).

## Licenza

GPL-3.0-or-later, vedi [LICENSE](LICENSE). © 2026 Enrico Miot (EndrX), fondatore e manutentore di Skorpion OS.
