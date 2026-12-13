import unittest
from jev_qgis_review.core import FeatureRecord, parse_response
class Contract(unittest.TestCase):
    def test_confidence_and_threshold_are_finite_numeric_probabilities(self):
        features=[FeatureRecord('a',{})]
        def response(value):
            return {'answers':{'feature_0':{'type':'choice','choice':'ready','confidence':value}}}
        for invalid in (True,'1',float('nan'),1.1):
            with self.assertRaisesRegex(ValueError,'Invalid confidence'):
                parse_response(response(invalid),features,['ready'])
        with self.assertRaises(ValueError):
            parse_response(response(1),features,['ready'],threshold=float('nan'))
        self.assertFalse(parse_response(response(0.75),features,['ready'])[0]['reviewRequired'])
