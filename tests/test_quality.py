import numpy as np

from facecheck_quality.quality import laplacian_variance, quality_report, to_gray

def test_gray_conversion_shape():
    img = np.zeros((8, 8, 3), dtype=np.uint8)
    assert to_gray(img).shape == (8, 8)

def test_flat_image_is_not_sharp():
    assert laplacian_variance(np.zeros((16, 16), dtype=np.uint8)) == 0.0

def test_report_flags_flat_image():
    report = quality_report(np.zeros((16, 16), dtype=np.uint8))
    assert report["usable"] is False
    assert set(report) == {"sharpness", "exposure", "dynamic_range", "usable"}
