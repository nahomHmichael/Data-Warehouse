import unittest

from trajectory import parse_row


class TrajectoryTest(unittest.TestCase):
    def test_two_points(self):
        vehicle, points = parse_row("7;Car;12;30;37;23;31;0;0;0;37.1;23.1;32;0;0;1;")
        self.assertEqual(vehicle, (7, "Car", 12.0, 30.0))
        self.assertEqual(len(points), 2)
        self.assertEqual(points[1], (37.1, 23.1, 32.0, 0.0, 0.0, 1.0))

    def test_rejects_incomplete_point(self):
        with self.assertRaises(ValueError):
            parse_row("7;Car;12;30;37;23")
