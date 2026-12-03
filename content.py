"""Profile, publications, CAD models and outreach shown on the site.

Images are (wix_media_id, extension, caption); the file lives at images/<id>.<ext>.
Edit this file (or analyses.py) and push: the site rebuilds itself.
"""

EMAIL = "malhar.sonaniskar@noirlab.edu"
PHONE = "520-318-8402"

PROFILES = [
    ("LinkedIn", "https://www.linkedin.com/in/malhar-sonaniskar/"),
    ("ORCID", "https://orcid.org/0000-0002-4573-3027"),
    ("GitHub", "https://github.com/MalharS?tab=repositories"),
    ("GrabCAD", "https://grabcad.com/malhar.sonaniskar-3"),
]

# Landing page text (same as the Wix site)
TITLE = "Mechanical Design Engineer,"
EMPLOYERS = [("Vera C. Rubin Observatory", "https://rubinobservatory.org/"), ("NOIRLab", "https://noirlab.edu/public/")]
BIO = [
    "A mechanical engineer specializing in finite element analysis (FEA) and thermal engineering. "
    "This expertise is paired with a deep enthusiasm for Astronomy and Space Science, especially in "
    "exploring engineering innovations within these fields.",
    "Currently working at NOIRLab in Tucson, AZ, with the Vera C. Rubin Observatory, funded under the "
    "National Science Foundation and U.S. Department of Energy - Office of Science.",
]

PHOTO = ("3c86d0_b58870f2f867456fb87f7b7678e2c4eb", "jpeg", "Malhar Sonaniskar")

PUBLICATIONS = [
    ("Malhar Sonaniskar et al.",
     "Determining stress-based bending mode limits for the Vera C. Rubin Observatory M1M3 active mirror system",
     "Proc. SPIE 14152, Modeling, Systems Engineering, and Project Management for Astronomy XII, 141522D (2026)",
     "https://doi.org/10.1117/12.3105515", True),
    ("HyeYun Park et al.",
     "Rubin M1M3 dynamic performance: stability and actuation during operations",
     "Proc. SPIE 14151, Observatory Operations: Strategies, Processes, and Systems XI, 141512C (2026)",
     "https://doi.org/10.1117/12.3106252", False),
    ("Elana K. Urbach et al.",
     "Commissioning and performance of the M1M3 thermal control system for the Vera C. Rubin Observatory",
     "Proc. SPIE 14147, Ground-based and Airborne Telescopes XI, 141474H (2026)",
     "https://doi.org/10.1117/12.3100842", False),
    ("Felipe Daruich et al.",
     "Rubin Observatory primary tertiary mirror cell assembly: final integration and commissioning",
     "Proc. SPIE 13094, Ground-based and Airborne Telescopes X, 1309451 (2024)",
     "https://doi.org/10.1117/12.3036881", False),
    ("Gabriele Rodeghiero et al.",
     "The Vera C. Rubin's M2 support system integration and verification at the TMA",
     "Proc. SPIE 13094, Ground-based and Airborne Telescopes X, 130942D (2024)",
     "https://doi.org/10.1117/12.3019210", False),
]

WRITING = [
    ("Thermal Management of EV Battery Pack", "Paper",
     "A review of thermal management approaches for EV battery packs, followed by the design and simulation "
     "of a forced-convection immersion system that heats and cools 21700 lithium-ion cells with pressurized air. "
     "Covers heat generation and temperature gradients, resistive heater sizing for extreme cold, and a refrigeration "
     "cycle study to choose refrigerant and mass flow rates. ANSYS Fluent thermal, velocity and pressure fields are "
     "checked against theory.",
     "files/ev-battery-thermal-management.pdf",
     "https://a56ac7ac-724c-47a3-b6da-cb13cdf506d5.filesusr.com/ugd/3c86d0_8601b26a7fa644a0b27e17595c59f53a.pdf"),
    ("Bloch's Theorem: Quantum Mechanics in Crystals", "Presentation",
     "Prepared for APM 598, Mathematics of Quantum Mechanics. Introduces crystal lattices and the wave functions of "
     "particles in them, then works through Bloch's theorem by applying periodic boundary conditions to the "
     "time-independent Schrödinger equation.",
     "files/blochs-theorem.pdf",
     "https://a56ac7ac-724c-47a3-b6da-cb13cdf506d5.filesusr.com/ugd/3c86d0_8affb818e5aa49f7b1ac916480e90295.pdf"),
]

CAD = [
    ("3c86d0_14effce44d424166818a92c2c702011d", "jpg", "Pneumatic actuator"),
    ("3c86d0_54b413b41e3d40ceb334560b218b1d11", "jpg", "End cap with bearings"),
    ("3c86d0_f47d83e0de904d0ab2c6f35243b0e534", "jpg", "Copper heat sink"),
    ("3c86d0_8a6765b5d29e4342b13bb977b62e6c16", "jpg", "Starlink antenna"),
    ("3c86d0_fbf4658d7ab54c6f9dcafc6b2df218af", "jpg", "Cu heat sink with Al plate fins"),
    ("3c86d0_1bd8aedb62dd41aa8fb09d4ca9e3d829", "jpg", "Strut mount, view 1"),
    ("3c86d0_1ef96e4488344a12b2c71bdeec67d3d6", "jpg", "CPU cooling fan"),
    ("3c86d0_2b80f00f7e43482eab850112720884e8", "jpg", "Strut mount, view 2"),
    ("3c86d0_018fdd8cd1404a11afbdf9b4b495aa1e", "jpg", "Cu heat pipe with fins"),
    ("3c86d0_7f2e729964b74dd0902510f8415d1b24", "jpg", "SpaceX droneship"),
    ("3c86d0_87a60a31fabd4c0aa541317b073ae295", "jpg", "Sheet metal Al electronics enclosure"),
    ("3c86d0_92adf7a3b4c0466798bc9c4bb96209ad", "jpg", "Linear automation rig"),
    ("3c86d0_9823fbcd805d41878a6e54d5e282a050", "jpg", "Klein flask"),
]

VOLUNTEER = [
    dict(org="Jyotirvidya Parisanstha, Pune", role="Amateur Astronomer", url="https://jvppune.in/",
         points=["Astronomy public outreach activities such as star parties, organizing annual exhibitions, "
                 "and delivering public lectures",
                 "Observations of eclipses, occultations, variable stars and deep-sky objects"],
         links=[("Media coverage", "https://timesofindia.indiatimes.com/life-style/spotlight/"
                 "for-these-youngsters-its-all-about-breaking-myths-around-astronomy/articleshow/68059262.cms"),
                ("About Jyotirvidya Parisanstha", "https://jvppune.in/")],
         img=("3c86d0_f2c95b8bb0be4fe998af3b6ccf3daa8d", "png", "Jyotirvidya Parisanstha outreach")),
    dict(org="Society of Automotive Engineers", role="Student Committee Member, Collegiate Chapter", url=None,
         points=["Planning and organizing industrial visits and technical competitions"],
         links=[], img=None),
]
