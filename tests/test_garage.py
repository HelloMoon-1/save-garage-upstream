import json
import pathlib
import struct
import sys
import unittest
import zlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'engine'))
import vehicle_editor as garage


class GarageTest(unittest.TestCase):
    def test_plate_roundtrip_and_stale_crc(self):
        mh = garage.vehicledata.MODEL_BY_ID['lazer']
        spec, _, _, _, _, _, parts = garage.vehicledata.STOCK_BUILDS[mh]
        raw = garage.vb.build_stock_record(spec, mh, parts, 'GARAGE', 2)
        rows = [{garage.ID: 123, garage.VERSION: 1, garage.CRC: zlib.crc32(raw),
                 garage.BYTES: {'$content': 'char_array', '$data': list(raw)}}]
        obj = rows
        for key in reversed(garage.PATH):
            obj = {key: obj}
        text = json.dumps(obj, separators=(',', ':')).encode()
        data = b'JSAV' + struct.pack('<8I', 3, 1, 0, garage.SEC, 1, 0, 36, len(text)) + text
        original = garage.read_text(text)['records'][0]
        change = {k: original[k] for k in ('id', 'row', 'crc')}
        change.update(value='GARAGE', newValue='PLATE1')
        updated, _ = garage.apply(data, {'edits': [change]})
        record = garage.read_text(garage.fl.Save(updated).text(garage.SEC))['records'][0]
        self.assertEqual(record['plate'], 'PLATE1')
        self.assertTrue(record['crcValid'])
        with self.assertRaises(garage.fl.FeatureError):
            garage.apply(updated, {'edits': [change]})

    def test_aircraft_and_military_use_borrowed_registrations(self):
        for model in ('lazer', 'rhino', 'shamal'):
            self.assertTrue(garage.uses_bike_registration(garage.vehicledata.MODEL_BY_ID[model]))
        self.assertFalse(garage.uses_bike_registration(garage.vehicledata.MODEL_BY_ID['carbonrs']))
