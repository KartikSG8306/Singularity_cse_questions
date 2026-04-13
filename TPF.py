import lightkurve as lk
import matplotlib.pyplot as plt

search_result = lk.search_targetpixelfile("Kepler-10", mission="Kepler")

tpf = search_result.download()

tpf.plot()

lc_default = tpf.to_lightcurve()

threshold_mask = tpf.create_threshold_mask(threshold=3)
lc_custom = tpf.to_lightcurve(aperture_mask=threshold_mask)

lc_default.plot(label="Default Aperture")
lc_custom.plot(label="Custom Aperture")

plt.legend()
plt.title("Light Curve Comparison")
plt.show()









