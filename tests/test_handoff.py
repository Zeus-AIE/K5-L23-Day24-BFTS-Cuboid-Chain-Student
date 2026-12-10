import math
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from handoff import export_rows, import_requests, map_imported_ids, predecessor


def task_labels():
    return [SimpleNamespace(id=100 + i, name=name, attributes=[SimpleNamespace(id=6 + i, name="pp_id")])
            for i, name in enumerate(("Car", "Truck", "Bus", "Cyclist", "Pedestrian"), 1)]


class HandoffTest(unittest.TestCase):
    def test_predecessor_follows_approved_handoff_order(self):
        self.assertEqual(predecessor(1, "L1", "K1"), "r1_L1_T")
        self.assertEqual(predecessor(1, "L1", "K2"), "r1_L1_K1")
        self.assertEqual(predecessor(2, "L5", "T"), "r1_L5_K2")

    def test_import_and_export_keep_shared_id_even_after_class_change(self):
        box = dict(frame="s01f02", id="91", cls="Car", x=10., y=0., z=-0.9,
                   l=4.1, w=1.7, h=1.6, yaw=0.2, occluded="1")
        labels = task_labels()
        car, truck = labels[:2]
        frames = ["s01f01", "s01f02"]
        request, = import_requests([box], frames, labels)
        self.assertEqual((request.frame, request.occluded), (1, True))
        imported = SimpleNamespace(id=104, frame=request.frame, type=request.type, label_id=car.id,
                                   points=request.points, occluded=request.occluded, attributes=request.attributes)
        mapping = map_imported_ids([imported], frames, labels)
        self.assertEqual(mapping, {"s01f02/104": "91"})
        imported.label_id = truck.id
        imported.attributes = []
        added = SimpleNamespace(**{**vars(imported), "id": 105, "occluded": False})
        rows = export_rows([imported, added], frames, labels, mapping, "r1_L1_K1")
        self.assertEqual([r[:3] for r in rows], [("s01f02", "91", "Truck"),
                                                 ("s01f02", "r1-L1-K1-105", "Truck")])
        self.assertEqual(rows[0][-1], 1)

    def test_rejects_bad_geometry_and_frame(self):
        box = dict(frame="s01f02", id="p1", cls="Car", x=math.nan, y=0., z=0.,
                   l=4.1, w=1.7, h=1.6, yaw=0., occluded="0")
        with self.assertRaises(ValueError):
            import_requests([box], ["s01f02"], task_labels())
        with self.assertRaises(ValueError):
            import_requests([{**box, "x": 1.}], ["s01f01"], task_labels())
