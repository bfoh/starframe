# Water-contact choreography

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/animation-motion/water_contact_good/track.json :: Emblem`  
Created: 2026-11-20T18:01:21  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CONTACT-TOUCH:0@f44 | -0.0236 | in [-0.08, 0.01] | PASS | the lowest point must meet the water on the contact frame (hover = no contact, deep = plunge) |
| CONTACT-TOUCH:1@f72 | -0.0288 | in [-0.08, 0.01] | PASS | the lowest point must meet the water on the contact frame (hover = no contact, deep = plunge) |
| CONTACT-MEASURED | {'missing': [], 'unplanned': []} | == {'missing': [], 'unplanned': []} | PASS | measured touches must be exactly the planned ones |
| CONTACT-NO-PENETRATION | 0 item(s) | empty None | PASS | the object passes through the surface away from a contact |
| RIPPLE-SYNC-TIME:0@f44 | 0 | in [-1, 1] | PASS | ripple onset frame minus measured contact frame |
| RIPPLE-SYNC-PLACE:0@f44 | 0 | <= 0.15 | PASS | ripple source distance from the measured touch point (m) |
| CONTACT-MOMENTUM:0@f44 | 0.092 | in [0.03, 0.3] | PASS | horizontal speed must drop at the contact: the water takes momentum |
| CONTACT-REBOUND:0@f44 | True | == True | PASS | vertical velocity reverses at the contact (before -1.35, after +0.86 m/s) |
| RIPPLE-SYNC-TIME:1@f72 | 0 | in [-1, 1] | PASS | ripple onset frame minus measured contact frame |
| RIPPLE-SYNC-PLACE:1@f72 | 0 | <= 0.15 | PASS | ripple source distance from the measured touch point (m) |
| CONTACT-MOMENTUM:1@f72 | 0.092 | in [0.03, 0.3] | PASS | horizontal speed must drop at the contact: the water takes momentum |
| CONTACT-REBOUND:1@f72 | True | == True | PASS | vertical velocity reverses at the contact (before -0.73, after +0.69 m/s) |
| MOT-ACCEL-KICK | 0 item(s) | empty None | PASS | velocity jumps outside the designed contacts |

## Notes

- measured contact frames [44, 72]; planned [44, 72]; min gap -0.0288 m at frame 72
