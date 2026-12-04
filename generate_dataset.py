"""Deterministic educational cases; no experimental or proprietary data."""
import json, math
from pathlib import Path
ROOT = Path(__file__).parent

def build():
    cases=[]
    def add(cat,prompt,value,unit,solution,rtol=0.005,atol=1e-8):
        cases.append(dict(id=f'chem-{len(cases)+1:03}',category=cat,prompt=prompt,expected=value,unit=unit,solution=solution,rtol=rtol,atol=atol))
    R=8.314462618
    for i in range(10):
        n=1+i*.25; t=280+10*i; v=10+i*2
        add('thermodynamics',f'An ideal gas contains {n} mol at {t} K in {v} L. Calculate pressure in kPa using R=8.314462618 kPa L mol^-1 K^-1.',n*R*t/v,'kPa','P=nRT/V.')
        h=-40+3*i; s=-100+5*i; t=290+10*i
        add('thermodynamics',f'At {t} K, reaction enthalpy is {h} kJ/mol and entropy is {s} J/(mol K). Calculate Gibbs energy in kJ/mol.',h-t*s/1000,'kJ/mol','Delta G=Delta H-T Delta S; convert entropy to kJ/(mol K).')
        k=.02+.01*i; t=10+2*i; a=.5+.1*i
        add('kinetics',f'For irreversible first-order decay with k={k:.3f} s^-1 and initial concentration {a:.2f} mol/L, calculate concentration after {t} s in mol/L.',a*math.exp(-k*t),'mol/L','[A]=[A]0 exp(-kt).')
        k1=.01*(i+1)
        add('kinetics',f'A first-order reaction has k={k1:.3f} s^-1. Calculate its half-life in seconds.',math.log(2)/k1,'s','t_half=ln(2)/k.')
        c=.001*(i+1)
        add('equilibrium',f'At 25 C, assume ideal complete dissociation of HCl at {c:.3f} mol/L and neglect water autoionization. Calculate pH.',-math.log10(c),'pH','pH=-log10([H+]/1 mol/L).')
        acid=.10+.01*i; base=.08+.02*i
        add('equilibrium',f'An ideal buffer has acid concentration {acid:.3f} mol/L, conjugate base {base:.3f} mol/L and pKa=4.76. Calculate pH using Henderson-Hasselbalch.',4.76+math.log10(base/acid),'pH','pH=pKa+log10(base/acid).')
        eps=1000+100*i; l=1+.1*i; c=.0001*(i+1)
        add('spectroscopy',f'Using Beer-Lambert law, molar absorptivity={eps} L/(mol cm), path={l:.1f} cm and concentration={c:.4f} mol/L. Calculate dimensionless absorbance.',eps*l*c,'1','A=epsilon*l*c.')
        wave=400+20*i
        add('spectroscopy',f'Calculate photon energy in eV for wavelength {wave} nm using hc=1239.841984 eV nm.',1239.841984/wave,'eV','E=hc/lambda.')
        e0=1.1; q=.1*(i+1); t=298.15; F=96485.33212
        add('electrochemistry',f'At 298.15 K a two-electron cell has E0=1.1 V and dimensionless reaction quotient Q={q:.2f}. Calculate cell voltage using R=8.314462618 J/(mol K), F=96485.33212 C/mol.',e0-R*t/(2*F)*math.log(q),'V','E=E0-RT/(nF)*ln(Q).')
        cur=.5+.2*i; t=60+30*i
        add('electrochemistry',f'Constant current {cur:.1f} A flows for {t} s. Calculate moles of electrons transferred using F=96485.33212 C/mol.',cur*t/F,'mol','n=It/F.')
        m=2+i; mm=58.44; v=.2+.05*i
        add('stoichiometry',f'Dissolve {m} g NaCl (molar mass 58.44 g/mol) to final volume {v:.2f} L. Calculate formal concentration in mol/L.',m/mm/v,'mol/L','c=(mass/molar mass)/volume.')
        h=2+i; o=1+i*.2
        add('stoichiometry',f'For 2 H2 + O2 -> 2 H2O, start with {h} mol H2 and {o:.1f} mol O2. Assuming complete reaction, calculate maximum mol H2O.',min(h,2*o),'mol','Product moles=min(n(H2),2*n(O2)).')
    return cases

if __name__=='__main__':
    cases=build(); (ROOT/'data').mkdir(exist_ok=True)
    for name,obj in [('benchmark.json',cases),('prompts.json',[{k:c[k] for k in ('id','category','prompt','unit')} for c in cases])]:
        (ROOT/'data'/name).write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
