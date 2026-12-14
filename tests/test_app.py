import tempfile, unittest, json
from pathlib import Path
from app import create_app

class AppSmokeTest(unittest.TestCase):
    def test_missing_data(self):
        with tempfile.TemporaryDirectory() as tmp:
            client = create_app(tmp).test_client()
            self.assertEqual(client.get('/').status_code, 200)
            self.assertEqual(client.get('/api/health').status_code, 503)
            self.assertEqual(client.get('/api/bootstrap').status_code, 503)
            self.assertEqual(client.get('/api/cells/42').status_code, 404)
            self.assertEqual(client.get('/prototype').status_code, 404)
    def test_fixture(self):
        # Synthetic route fixture, not research data.
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            for n in ['metadata.json','city.json','profiles.json','scenarios.json','barangays.geojson']:
                (p/n).write_text(json.dumps({'fixture':True}))
            (p/'cells').mkdir()
            (p/'cells'/'1.geojson').write_text('{"type":"FeatureCollection","features":[]}')
            client=create_app(p).test_client()
            self.assertEqual(client.get('/api/health').status_code,200)
            self.assertEqual(client.get('/prototype').status_code,404)
            self.assertNotIn(b'data-page="preview"',client.get('/').data)
            self.assertTrue(client.get('/api/bootstrap').get_json()['meta']['fixture'])
            with client.get('/api/cells/1') as response:
                self.assertEqual(response.status_code,200)
                self.assertEqual(response.mimetype,'application/geo+json')

if __name__=='__main__':unittest.main()
