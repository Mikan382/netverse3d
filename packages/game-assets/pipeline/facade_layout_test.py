import unittest

from facade_layout import facade_layout, mask_sample


class FacadeLayoutTest(unittest.TestCase):
    def test_ba_kiểu_dùng_cùng_nhịp_và_tỉ_lệ_cửa_sáng(self):
        for style in ('curtain', 'punched', 'fins'):
            layout = facade_layout(4, 8, 3, 4, style=style, seed=17)
            self.assertEqual(len(layout['cells']), 12)
            self.assertEqual(sum(cell['lit'] for cell in layout['cells']), 4)
            self.assertEqual(sum(cell['lit'] and cell['warm'] for cell in layout['cells']), 1)
            self.assertEqual(layout, facade_layout(4, 8, 3, 4, style=style, seed=17))
            self.assertNotEqual(layout['cells'], facade_layout(4, 8, 3, 4, style=style, seed=91)['cells'])

    def test_hai_biên_sáng_và_tắt_không_lẫn_với_khung(self):
        for ratio, count in ((0, 0), (1, 6)):
            layout = facade_layout(4, 4, 3, 2, lit_ratio=ratio)
            self.assertEqual(sum(cell['lit'] for cell in layout['cells']), count)
            for cell in layout['cells']:
                x0, z0, x1, z1 = cell['rect']
                sample = mask_sample(layout, (x0 + x1) / 2, (z0 + z1) / 2)
                self.assertEqual(sample['glass'], True)
                self.assertEqual(sample['lit'], bool(ratio))
            self.assertEqual(mask_sample(layout, 0, 0)['glass'], False)

    def test_cửa_nằm_trong_mặt_tiền_và_bản_xa_lấy_đúng_ảnh_của_bản_gần(self):
        for style in ('curtain', 'punched', 'fins'):
            layout = facade_layout(4, 8, 3, 4, style=style)
            for cell in layout['cells']:
                x0, z0, x1, z1 = cell['rect']
                self.assertTrue(-2 < x0 < x1 < 2)
                self.assertTrue(0 < z0 < z1 < 8)
                self.assertEqual(mask_sample(layout, (x0 + x1) / 2, (z0 + z1) / 2)['key'], cell['key'])

    def test_từ_chối_tham_số_không_hợp_lệ(self):
        for options in ({'width': 0}, {'height': float('inf')}, {'columns': 0},
                        {'rows': 1.5}, {'style': 'unknown'}, {'lit_ratio': 1.1}, {'seed': 'bad'}):
            with self.assertRaises(ValueError):
                facade_layout(**{'width': 4, 'height': 4, 'columns': 3, 'rows': 2, **options})


if __name__ == '__main__':
    unittest.main()
