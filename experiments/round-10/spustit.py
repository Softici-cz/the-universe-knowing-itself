"""Spuštění kontrol v samostatných procesech. Python 3.12 a závislosti v requirements.txt."""
from pathlib import Path
import subprocess
import sys

def main():
    if not __debug__:
        raise RuntimeError("Použij Python bez přepínače -O.")
    root=Path(__file__).resolve().parent
    out=root/'vystupy'
    out.mkdir(exist_ok=True)
    for f in ['hra','rady','vyber','relace','kvadraticke','porovnej','filtr','druhy_filtr']:
        result=subprocess.run([sys.executable,'-B',f+'.py'],cwd=root,stdout=subprocess.PIPE,check=True)
        if f in ('relace','kvadraticke','porovnej'):
            (out/(f+'.txt')).write_bytes(result.stdout)
        print(f+'.py')
        print(result.stdout.decode('utf-8'))
    print('Výpočty dokončeny.')

if __name__=='__main__':main()
