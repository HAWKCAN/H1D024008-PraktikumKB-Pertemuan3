import numpy as np
import skfuzzy as fuzz
import matplotlib.pyplot as plt
from skfuzzy import control as ctrl

barangTerjual = ctrl.Antecedent(np.arange(0, 101, 1), 'barangTerjual')
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
hargaPerItem = ctrl.Antecedent(np.arange(0, 100001, 1), 'hargaPerItem')
profit = ctrl.Antecedent(np.arange(0, 40000001, 1), 'profit')
stokMakanan = ctrl.Consequent(np.arange(0, 1001, 1), 'stokMakanan')

barangTerjual['Rendah'] = fuzz.trimf(barangTerjual.universe, [0, 0, 40])
barangTerjual['Sedang'] = fuzz.trimf(barangTerjual.universe, [30, 50, 70])
barangTerjual['Tinggi'] = fuzz.trimf(barangTerjual.universe, [60, 100, 100])

permintaan['Rendah'] = fuzz.trimf(permintaan.universe, [0, 0, 100])
permintaan['Sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['Tinggi'] = fuzz.trimf(permintaan.universe, [200, 300, 300])

hargaPerItem['Murah'] = fuzz.trimf(hargaPerItem.universe, [0, 0, 40000])
hargaPerItem['Sedang'] = fuzz.trimf(hargaPerItem.universe, [30000, 50000, 80000])
hargaPerItem['Mahal'] = fuzz.trimf(hargaPerItem.universe, [60000, 100000, 100000])

profit['Rendah'] = fuzz.trimf(profit.universe, [0, 0, 10000000])
profit['Sedang'] = fuzz.trimf(profit.universe, [1000000, 20000000, 25000000])
profit['Tinggi'] = fuzz.trimf(profit.universe, [15000000, 40000000, 40000000])

stokMakanan['Sedang'] = fuzz.trimf(stokMakanan.universe, [100, 500, 900])
stokMakanan['Banyak'] = fuzz.trimf(stokMakanan.universe, [600, 1000, 1000])

aturan1 = ctrl.Rule(barangTerjual['Tinggi'] & permintaan['Tinggi'] & hargaPerItem['Murah'] & profit['Tinggi'], stokMakanan['Banyak'])
aturan2 = ctrl.Rule(barangTerjual['Tinggi'] & permintaan['Tinggi'] & hargaPerItem['Murah'] & profit['Sedang'], stokMakanan['Sedang'])
aturan3 = ctrl.Rule(barangTerjual['Tinggi'] & permintaan['Sedang'] & hargaPerItem['Murah'] & profit['Sedang'], stokMakanan['Sedang'])
aturan4 = ctrl.Rule(barangTerjual['Sedang'] & permintaan['Tinggi'] & hargaPerItem['Murah'] & profit['Sedang'], stokMakanan['Sedang'])
aturan5 = ctrl.Rule(barangTerjual['Sedang'] & permintaan['Tinggi'] & hargaPerItem['Murah'] & profit['Tinggi'], stokMakanan['Banyak'])
aturan6 = ctrl.Rule(barangTerjual['Rendah'] & permintaan['Rendah'] & hargaPerItem['Sedang'] & profit['Sedang'], stokMakanan['Sedang'])

engine = ctrl.ControlSystem([aturan1, aturan2, aturan3, aturan4, aturan5, aturan6])
system = ctrl.ControlSystemSimulation(engine)

system.input['barangTerjual'] = 80
system.input['permintaan'] = 255
system.input['hargaPerItem'] = 25000
system.input['profit'] = 3500000
system.compute()

hasil = system.output['stokMakanan']
print(f"Stok Makanan yang Dibutuhkan: {hasil:.2f}")

stokMakanan.view(sim=system)
plt.show()