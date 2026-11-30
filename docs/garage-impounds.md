# Impound parking and phone delivery

A player reported trouble summoning vehicles through Scooter Brothers after moving them to impounds. The table compares two versions of the same edited story save. Each vehicle kept its SaveKey, registration and binary vehicle record. Only the inventory section changed.

| Vehicle | Previous property and space | Impound used for comparison |
| --- | --- | --- |
| P-996 LAZER | `0x5c9c70e7`, first space | Gellhorn, first space |
| APC | `0x5c9c70e7`, second space | Ambrosia, first space |
| Rhino | `0x4035403b`, first space | Capri, first space |
| Ridgway | Starlet Garage (`0x3ce76600`), first space | Key Lento, first space |

In the earlier save each row's `ParkingSpots` value matched its `SlotIds` value and `Properties` held the property hash. In the impound copy all four rows had zero in both `ParkingSpots` and `Properties`. Their parent references pointed to the four impounds and their slot IDs identified the first space. The comparison does not isolate which field the game's phone delivery checks.

For a Garage picker, distinguish impounds from normal parking and keep a vehicle in its previously working garage when phone delivery matters. A console retest can compare the same vehicle before and after moving it, with its registration and vehicle record held fixed.
