import unittest
from lesson import py, review


class Lesson(unittest.TestCase):
    def test_atomic(self):
        before = dict(py.PHRASES_DICT)
        for bad in ([], [['']], ['shi'], [[],[]]):
            with self.assertRaises(ValueError):
                py.load_phrases_dict({'新词':[['xīn'],['cí']], '室':bad})
            self.assertEqual(before,py.PHRASES_DICT)

    def test_context(self):
        self.assertFalse(review('我在教师办公室看书'))
        self.assertFalse(review(''))

    def test_pairs(self):
        a,b = review('看书在和朋友去教师练习')
        self.assertIn('同音待核',a)
        self.assertIn('jiào shī → 教室 jiào shì',b)

    def test_target(self):
        self.assertTrue(all('符合示例' in s for s in review('看书再和朋友去教室练习')))

    def test_idiom(self):
        self.assertEqual(py.annotate_idiom('山高水长')['注音'],'shān gāo shuǐ cháng')


if __name__ == '__main__':
    unittest.main()
