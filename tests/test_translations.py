import json
import os
import re
import unittest

EDITOR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools', 'editor')


def unique_keys(pairs):
    keys = [k for k, _ in pairs]
    repeated = {k for k in keys if keys.count(k) > 1} if len(set(keys)) != len(keys) else set()
    if repeated:
        raise ValueError('repeated keys: %s' % sorted(repeated))
    return dict(pairs)


class Translations(unittest.TestCase):
    def test_dictionaries(self):
        for name in ('i18n_en.json', 'i18n_ru.json'):
            with self.subTest(name), open(os.path.join(EDITOR, name), encoding='utf-8') as f:
                texts = json.load(f, object_pairs_hook=unique_keys)
                # {} takes the next value and {2} the second one: a translation cannot use more values than its key has
                wrong = [k for k, v in texts.items() if v and '{}' in k
                         and (v.count('{}') > k.count('{}') or any(not 1 <= int(n) <= k.count('{}') for n in re.findall(r'\{(\d+)\}', v)))]
                self.assertEqual(wrong, [])


if __name__ == '__main__':
    unittest.main()
