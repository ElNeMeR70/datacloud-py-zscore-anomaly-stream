import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(core.z_outliers([10, 11, 10, 10, 10, 99]), [99])
if __name__=='__main__': unittest.main()
