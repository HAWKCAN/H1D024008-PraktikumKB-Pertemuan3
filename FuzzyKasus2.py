import numpy as np
import skfuzzy as fuzz
import matplotlib.pyplot as plt
from skfuzzy import control as ctrl


kejelasanInfo = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasanInfo')
kejelasanSyarat = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasanSyarat')
kemampuanPetugas = ctrl.Antecedent(np.arange(0, 101, 1), 'kemampuanPetugas')
sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'sarpras')

# Consequent
kepuasan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan')

# Membership functions - Input
for var in [kejelasanInfo, kejelasanSyarat, kemampuanPetugas, sarpras]:
    var['TidakMemuaskan']  = fuzz.trimf(var.universe, [0, 0, 60])
    var['CukupMemuaskan']  = fuzz.trimf(var.universe, [0, 50, 100])
    var['Memuaskan']       = fuzz.trimf(var.universe, [60, 100, 100])

# Membership functions - Output
kepuasan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan')

kepuasan['TidakMemuaskan']  = fuzz.trimf(kepuasan.universe, [0, 0, 75])
kepuasan['KurangMemuaskan'] = fuzz.trimf(kepuasan.universe, [50, 75, 150])
kepuasan['CukupMemuaskan']  = fuzz.trimf(kepuasan.universe, [100, 175, 250]) 
kepuasan['Memuaskan']       = fuzz.trimf(kepuasan.universe, [250, 275, 350])
kepuasan['SangatMemuaskan'] = fuzz.trimf(kepuasan.universe, [325, 400, 400])


# Rules
r1  = ctrl.Rule(kejelasanInfo['TidakMemuaskan'] & kejelasanSyarat['TidakMemuaskan'] & kemampuanPetugas['TidakMemuaskan'] & sarpras['TidakMemuaskan'], kepuasan['TidakMemuaskan'])
r2  = ctrl.Rule(kejelasanInfo['TidakMemuaskan'] & kejelasanSyarat['TidakMemuaskan'] & kemampuanPetugas['TidakMemuaskan'] & sarpras['CukupMemuaskan'], kepuasan['TidakMemuaskan'])
r3  = ctrl.Rule(kejelasanInfo['TidakMemuaskan'] & kejelasanSyarat['TidakMemuaskan'] & kemampuanPetugas['TidakMemuaskan'] & sarpras['Memuaskan'],      kepuasan['TidakMemuaskan'])
r4  = ctrl.Rule(kejelasanInfo['TidakMemuaskan'] & kejelasanSyarat['TidakMemuaskan'] & kemampuanPetugas['CukupMemuaskan'] & sarpras['TidakMemuaskan'], kepuasan['TidakMemuaskan'])
r5  = ctrl.Rule(kejelasanInfo['TidakMemuaskan'] & kejelasanSyarat['TidakMemuaskan'] & kemampuanPetugas['CukupMemuaskan'] & sarpras['CukupMemuaskan'], kepuasan['TidakMemuaskan'])
r6  = ctrl.Rule(kejelasanInfo['TidakMemuaskan'] & kejelasanSyarat['TidakMemuaskan'] & kemampuanPetugas['CukupMemuaskan'] & sarpras['Memuaskan'],      kepuasan['CukupMemuaskan'])
r7  = ctrl.Rule(kejelasanInfo['TidakMemuaskan'] & kejelasanSyarat['TidakMemuaskan'] & kemampuanPetugas['Memuaskan']      & sarpras['TidakMemuaskan'], kepuasan['TidakMemuaskan'])
r8  = ctrl.Rule(kejelasanInfo['TidakMemuaskan'] & kejelasanSyarat['TidakMemuaskan'] & kemampuanPetugas['Memuaskan']      & sarpras['CukupMemuaskan'], kepuasan['CukupMemuaskan'])
r9  = ctrl.Rule(kejelasanInfo['TidakMemuaskan'] & kejelasanSyarat['TidakMemuaskan'] & kemampuanPetugas['Memuaskan']      & sarpras['Memuaskan'],      kepuasan['CukupMemuaskan'])
r10 = ctrl.Rule(kejelasanInfo['CukupMemuaskan'] & kejelasanSyarat['CukupMemuaskan'] & kemampuanPetugas['CukupMemuaskan'] & sarpras['Memuaskan'],      kepuasan['Memuaskan'])
r11 = ctrl.Rule(kejelasanInfo['CukupMemuaskan'] & kejelasanSyarat['CukupMemuaskan'] & kemampuanPetugas['Memuaskan']      & sarpras['Memuaskan'],      kepuasan['Memuaskan'])
r12 = ctrl.Rule(kejelasanInfo['CukupMemuaskan'] & kejelasanSyarat['Memuaskan']      & kemampuanPetugas['Memuaskan']      & sarpras['Memuaskan'],      kepuasan['SangatMemuaskan'])
r13 = ctrl.Rule(kejelasanInfo['Memuaskan']      & kejelasanSyarat['Memuaskan']      & kemampuanPetugas['Memuaskan']      & sarpras['Memuaskan'],      kepuasan['SangatMemuaskan'])

engine = ctrl.ControlSystem([r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13])
system = ctrl.ControlSystemSimulation(engine)

system.input['kejelasanInfo']    = 80
system.input['kejelasanSyarat']  = 60
system.input['kemampuanPetugas'] = 50
system.input['sarpras']          = 90
system.compute()

hasil = system.output['kepuasan']
print(f"Tingkat Kepuasan Pelayanan: {hasil:.2f}")

kepuasan.view(sim=system)
plt.show()