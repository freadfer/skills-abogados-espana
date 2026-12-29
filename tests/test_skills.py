import pathlib, unittest
ROOT=pathlib.Path(__file__).parents[1]
class Skills(unittest.TestCase):
    def test_five_skills(self):
        names=sorted(p.name for p in (ROOT/'skills').iterdir() if p.is_dir())
        self.assertEqual(names,['auditar-citas','gobernanza-ia-despacho','masc-lo-1-2025','notificaciones-certificado','tasacion-costas'])
        for n in names:
            t=(ROOT/'skills'/n/'SKILL.md').read_text(encoding='utf-8')
            self.assertIn('name: '+n,t); self.assertIn('## Límites',t)
if __name__=='__main__': unittest.main()
