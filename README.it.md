# AcademicGravity

[English](README.md) · [Türkçe](README.tr.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Italiano**

**Cinque competenze per la ricerca accademica in Google Antigravity**

Parti da una domanda di ricerca, da un elenco di riferimenti o da una bozza. Puoi svolgere una singola attività o seguire il manoscritto fino alla revisione, verificando ogni fase.

[**v1.4.0**](https://github.com/yonetici/AcademicGravity/releases/tag/v1.4.0) · [Verifica](audit/release-v14.md) · [Esempi](antigravity/EXAMPLES-PROMPTS.md) · [Modifiche](antigravity/CHANGELOG-port.md) · [Contribuire](CONTRIBUTING.md)

| Competenza|Quando usarla |
|---|---|
| `deep-research` | Confrontare le evidenze, verificare le affermazioni e pianificare una revisione sistematica. |
| `sr-screener` | Selezionare i record in base ai criteri di ammissibilità e documentare le esclusioni. |
| `academic-paper` | Preparare una scaletta, controllare le citazioni o rispondere ai revisori. |
| `academic-paper-reviewer` | Simulare la revisione tra pari e verificare che le modifiche rispondano alle osservazioni. |
| `academic-pipeline` | Coordinare ricerca, stesura, valutazione e revisione. |

## Scegli un pacchetto

Scarica ed estrai un solo ZIP. Il plugin include un avviso di inizio sessione e un controllo delle operazioni di scrittura. Per un singolo progetto puoi usare le competenze autonome. Esegui i comandi del plugin dalla directory che contiene la cartella estratta.

### [Plugin · ZIP](https://github.com/yonetici/AcademicGravity/releases/download/v1.4.0/academic-research-skills-plugin-v1.4.0.zip)

```bash
agy plugin validate --strict ./academic-research-skills
agy plugin install ./academic-research-skills
```

### [Competenze autonome · ZIP](https://github.com/yonetici/AcademicGravity/releases/download/v1.4.0/academic-research-skills-antigravity-v1.4.0.zip)

Dalla radice del progetto sostituisci il percorso di esempio con quello dello script di installazione. Usa `--global` per tutti i progetti.

```bash
bash /path/to/academicgravity/install.sh --workspace
```

## Prima prova

Apri una nuova sessione e controlla `/skills`. Prova questo argomento di esempio.

> Usa academic-paper per strutturare una rassegna della letteratura sui metodi con cui gli studenti prendono appunti. Prima di scrivere, chiedimi quali fonti ho.

La prima risposta dovrebbe chiederti le fonti. Se si attiva un’altra competenza, indica esplicitamente nome e modalità.

## Verifiche eseguite

Il pacchetto ha superato 172 controlli prima e dopo l’estrazione e la convalida rigorosa della CLI. I 58 prompt statici coprono 35 modalità. La precisione del modello nelle sessioni reali resta da misurare.

Verifica ogni citazione. La simulazione non sostituisce la revisione umana indipendente. Chiedi il permesso prima di condividere manoscritti riservati. In caso di errore di analisi il controllo di scrittura può consentire l’operazione.

## Compilazione dai sorgenti

Nel repository clonato servono Python 3.13, Git, Bash, zip, unzip e la CLI di Antigravity.

```bash
git submodule update --init
python3.13 -m venv .venv313
.venv313/bin/python -m pip install -r requirements.txt
REQUIRE_AGY=1 tools/run_all_tests.sh
```

## Licenza e attribuzione

Adattamento dell’opera di Cheng-I Wu [academic-research-skills](https://github.com/Imbad0202/academic-research-skills). Attribuzione obbligatoria. Solo per uso non commerciale. [CC BY-NC 4.0](LICENSE) · [NOTICE](NOTICE.md)
