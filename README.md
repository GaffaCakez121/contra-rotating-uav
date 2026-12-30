# Contra-rotating propellers and their effect on thrust

<!-- navigation -->
[Interactive case study](https://javidgaffar.com/#propulsion) · [Full portfolio PDF](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf) · [All eight projects](https://github.com/javidgaffar)
<!-- /navigation -->

At 5,000 m and 2,000 rpm, the Fluent and CRotor estimates differ by 8 N at 100 m/s and 185 N at 120 m/s. That is where the performance estimate needs a closer check.

[Portfolio pages 22–26](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf#page=22) · [Standalone study](study.pdf) · [Matched thrust points](thrust.csv)

![Contra-rotating UAV | Propulsion and wake interaction](assets/studies/LES-wake.png)

## Reading the data

Two points selected from Table 8. Full radial and surface data for the follow-up calculations are in assets/studies/section-loads.csv and blade-pressure.csv.

## Scope and limitations

The wake and panel studies use separate assumptions. The BEng report is the source for maximum-speed predictions.

## Reproduce the check

Compare dissertation thrust predictions and check the pressure difference across blade sections. The additional wake visualisations are exploratory.

Run from the repository root with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python verify.py
```

## Supporting material

- [propulsion (png)](assets/technical/propulsion.png)
- [LES wake (mp4)](assets/studies/LES-wake.mp4)
- [Low order wake (mp4)](assets/studies/Low-order-wake.mp4)
- [section pressure (png)](assets/studies/section-pressure.png)
- [blade pressure (csv)](assets/studies/blade-pressure.csv)
- [section loads (csv)](assets/studies/section-loads.csv)
- [thrust (mp4)](assets/studies/thrust.mp4)
- [pressure rotor (mp4)](assets/studies/pressure-rotor.mp4)
- [rotors3d (mp4)](assets/studies/rotors3d.mp4)
