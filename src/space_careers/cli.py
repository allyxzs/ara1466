"""CLI: demo | plan <file> | grafico [path] | serve | --version"""
import json, sys
from pathlib import Path
from . import __version__
from .core import analyze, demo, grafico_svg
from .server import serve
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    args=[x for x in args if not x.startswith("--lang")]
    if not args or args[0] in ("-h","--help"):
        print("usage: ara1466 demo|plan <profile.json>|grafico [path]|serve|--version"); return 0
    cmd=args[0]
    if cmd=="--version": print(f"ara1466 {__version__}"); return 0
    if cmd=="demo": print(json.dumps(demo(),indent=2)); return 0
    if cmd=="plan":
        if len(args)<2: print("plan needs a JSON file",file=sys.stderr); return 2
        print(json.dumps(analyze(json.loads(Path(args[1]).read_text())),indent=2)); return 0
    if cmd=="grafico":
        out=Path(args[1]) if len(args)>1 else Path("assets/grafico.svg"); out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(grafico_svg()); print(out); return 0
    if cmd=="serve": serve(); return 0
    print(f"unknown command {cmd}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
