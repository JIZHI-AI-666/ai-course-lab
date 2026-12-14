import json, subprocess, sys, tempfile, unittest
from pathlib import Path
class LessonTests(unittest.TestCase):
 def cli(self,*args):return subprocess.run([sys.executable,'-m','pypinyin',*args],input='',text=True,capture_output=True,cwd=Path(__file__).parent)
 def test_original(self):self.assertEqual(self.cli('重庆银行').stdout.strip(),'chóng qìng yín háng')
 def test_styles(self):
  for style,expected in [('TONE','zhōng'),('NORMAL','zhong'),('TONE3','zhong1')]:self.assertEqual(json.loads(self.cli('--lesson-json','-s',style,'中').stdout)[0]['syllables'][0],[expected])
 def test_custom(self):self.assertEqual(json.loads(self.cli('--lesson-json','--lesson-dict','lesson_phrases.json','-s','TONE3','长大').stdout)[0]['syllables'],[['zhang3'],['da4']])
 def test_override(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'phrase.json';p.write_text(json.dumps({'重庆':[['zhòng'],['qìng']]},ensure_ascii=False));self.assertEqual(self.cli('--lesson-dict',str(p),'重庆').stdout.strip(),'zhòng qìng')
 def test_neutral(self):self.assertEqual(json.loads(self.cli('--lesson-json','--neutral-five','-s','TONE3','衣裳').stdout)[0]['syllables'],[['yi1'],['shang5']])
 def test_invalid(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'bad.json';p.write_text('{"重庆":[["chóng"]]}');r=self.cli('--lesson-dict',str(p),'重庆');self.assertNotEqual(r.returncode,0);self.assertIn('one pronunciation per character',r.stderr)
 def test_heteronym(self):self.assertGreater(len(json.loads(self.cli('--lesson-json','-m','重').stdout)[0]['syllables'][0]),1)
 def test_text(self):
  row=json.loads(self.cli('--lesson-json','中文 ABC!').stdout)[0];self.assertEqual(row['text'],'中文 ABC!');self.assertTrue(row['teacher_review_required'])
 def test_slug_reject(self):self.assertNotEqual(self.cli('--lesson-json','-f','slug','中').returncode,0)
if __name__=='__main__':unittest.main()
