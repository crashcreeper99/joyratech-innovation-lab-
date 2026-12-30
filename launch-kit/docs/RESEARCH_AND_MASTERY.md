# Deep engineering research and 2-year mastery

## First-principles teardown protocol
1. **Observe** exterior markings, ports, fasteners, failure history.
2. **Identify** intended function and subsystem blocks.
3. **Research** manufacturer datasheets, patents, service manuals and reference designs.
4. **Map energy** power sources, rails, protective components and heat paths.
5. **Map information** sensors, processors, clocks, buses, firmware and interfaces.
6. **Hypothesize** likely component roles and competing explanations.
7. **Test** only when the circuit is safe and the instrument/method are appropriate.
8. **Modify** a reversible feature, record before/after evidence.
9. **Verify** independent sources, uncertainty and reproducibility.
10. **Document** limits, source attribution and next questions.

## YouTube learning laboratory
- [Afrotechmods](https://www.youtube.com/@Afrotechmods): electronics.
- [Ben Eater](https://www.youtube.com/@BenEater): digital architecture.
- [Phil's Lab](https://www.youtube.com/@PhilsLab): PCB and embedded engineering.
- [EEVblog](https://www.youtube.com/@EEVblog): instrumentation.
- [DIY Perks](https://www.youtube.com/@DIYPerks): creative hardware modifications.
- [Brian Douglas](https://www.youtube.com/@BrianBDouglas): feedback control.
- [3Blue1Brown](https://www.youtube.com/@3blue1brown): mathematical insight.
- [Andrej Karpathy](https://www.youtube.com/@AndrejKarpathy): AI first principles.
- [MIT OCW](https://ocw.mit.edu/), [All About Circuits](https://www.allaboutcircuits.com/textbook/), [Espressif](https://docs.espressif.com/), [KiCad](https://www.kicad.org/), [FreeCAD](https://www.freecad.org/), [PulseView](https://sigrok.org/wiki/PulseView).

## Use current hardware
ESP32-S3 + INA219: low-voltage power analyzer. VL53L1X: optics/distance. MPU6050 or BNO085: motion and reference frames. Logic analyzer: I2C/SPI/UART. Pi 5 + camera: visual inspection. Salvaged boards: unpowered component and architecture maps. Any sEMG experiment involving a human requires safe, properly isolated instrumentation.

## Two-year progression counting college
Months 1–6: mathematics, circuit fundamentals, physics, C/Python, measurements.  
Months 7–12: data structures, embedded drivers, communications, PCB basics, instrumentation.  
Months 13–18: signals, control, robotics, computer vision, thermals, materials and 3D CAD.  
Months 19–24: independent systems integration, specialized AI, verified prototypes and commercial learning.

## Competency test
Explain without notes, derive equations, predict behavior, build independently, measure error, diagnose a safe fault, modify the design, and teach the complete system.

## Safety
Start with de-energized and low-voltage, current-limited circuits. Avoid mains, battery packs with damaged cells, charged high-voltage capacitors, CRTs, microwave appliances, powered console motherboards and safety-critical mobility controls without appropriate qualifications/equipment. Never bypass security or safety systems.
