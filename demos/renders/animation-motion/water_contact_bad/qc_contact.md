# Water-contact choreography

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/animation-motion/water_contact_bad/track.json :: Emblem`  
Created: 2026-11-20T18:12:42  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| CONTACT-TOUCH:0@f44 | 0.0804 | in [-0.08, 0.01] | FAIL | the lowest point must meet the water on the contact frame (hover = no contact, deep = plunge) |
| CONTACT-TOUCH:1@f72 | 0.0648 | in [-0.08, 0.01] | FAIL | the lowest point must meet the water on the contact frame (hover = no contact, deep = plunge) |
| CONTACT-MEASURED | {'missing': [44, 72], 'unplanned': []} | == {'missing': [], 'unplanned': []} | FAIL | measured touches must be exactly the planned ones |
| CONTACT-NO-PENETRATION | 0 item(s) | empty None | PASS | the object passes through the surface away from a contact |
| RIPPLE-SYNC-TIME:0@f44 | 4 | in [-1, 1] | FAIL | ripple onset frame minus measured contact frame |
| RIPPLE-SYNC-PLACE:0@f44 | 0 | <= 0.15 | PASS | ripple source distance from the measured touch point (m) |
| CONTACT-MOMENTUM:0@f44 | 0 | in [0.03, 0.3] | FAIL | horizontal speed must drop at the contact: the water takes momentum |
| CONTACT-REBOUND:0@f44 | True | == True | PASS | vertical velocity reverses at the contact (before -0.13, after +0.13 m/s) |
| RIPPLE-SYNC-TIME:1@f72 | 4 | in [-1, 1] | FAIL | ripple onset frame minus measured contact frame |
| RIPPLE-SYNC-PLACE:1@f72 | 0 | <= 0.15 | PASS | ripple source distance from the measured touch point (m) |
| CONTACT-MOMENTUM:1@f72 | 0 | in [0.03, 0.3] | FAIL | horizontal speed must drop at the contact: the water takes momentum |
| CONTACT-REBOUND:1@f72 | True | == True | PASS | vertical velocity reverses at the contact (before -0.11, after +0.53 m/s) |
| MOT-ACCEL-KICK | 0 item(s) | empty None | PASS | velocity jumps outside the designed contacts |

## Notes

- measured contact frames []; planned [44, 72]; min gap 0.0648 m at frame 72
