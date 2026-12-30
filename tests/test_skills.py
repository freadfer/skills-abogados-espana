import pathlib, re, unittest
ROOT=pathlib.Path(__file__).parents[1]
SKILLS=sorted(p for p in (ROOT/'skills').iterdir() if p.is_dir())
class Skills(unittest.TestCase):
    def test_five_skills(self):
        names=[p.name for p in SKILLS]
        self.assertEqual(names,['auditar-citas','gobernanza-ia-despacho','masc-lo-1-2025','notificaciones-certificado','tasacion-costas'])
        for p in SKILLS:
            text=(p/'SKILL.md').read_text(encoding='utf-8')
            for part in ('## Flujo','## Salida','## Fuentes','## Límites'): self.assertIn(part,text,p.name)
    def test_cabecera_legible_por_un_agente(self):
        # Los «---» y las claves deben ir a principio de línea, y la descripción
        # entre comillas porque lleva «: »; si no, la skill no se carga.
        for p in SKILLS:
            with self.subTest(p.name):
                m=re.match(r'---\nname: (\S+)\ndescription: "([^"\n]+)"\n---\n',(p/'SKILL.md').read_text(encoding='utf-8'))
                self.assertIsNotNone(m); self.assertEqual(m[1],p.name); self.assertLessEqual(len(m[2]),1024)
    def test_markdown_sin_sangria_accidental(self):
        # Cuatro espacios al empezar convierten el texto en un bloque de código.
        for f in [ROOT/'README.md',ROOT/'CONTRIBUTING.md',*(p/'SKILL.md' for p in SKILLS)]:
            with self.subTest(str(f.relative_to(ROOT))):
                self.assertNotRegex(f.read_text(encoding='utf-8'),r'(?m)^    ')
    def test_enlaces_internos(self):
        for f in ROOT.rglob('*.md'):
            for link in re.findall(r'\]\((?!https?:|#)([^)#]+)',f.read_text(encoding='utf-8')):
                with self.subTest(f'{f.name}: {link}'): self.assertTrue((f.parent/link).exists())
if __name__=='__main__': unittest.main()
