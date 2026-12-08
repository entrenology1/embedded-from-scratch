// weather-box.scad: an enclosure for the 70 x 45 mm weather board
board = [70, 45];      // PCB size in mm
wall = 2;
gap = 1;               // clearance around the board
inner_h = 26;          // height inside, enough for the Pico and OLED
lid_h = 3;
screw_d = 3.4;         // M3 plus clearance

outer = [board[0] + 2 * (wall + gap), board[1] + 2 * (wall + gap)];

module rounded_box(size, h, r = 3) {
    hull() {
        for (x = [r, size[0] - r], y = [r, size[1] - r])
            translate([x, y, 0]) cylinder(r = r, h = h, $fn = 32);
    }
}

module base() {
    difference() {
        rounded_box(outer, inner_h + wall);
        translate([wall, wall, wall]) rounded_box([outer[0] - 2 * wall, outer[1] - 2 * wall], inner_h + 1);
        // USB opening on the left end
        translate([-1, outer[1] / 2 - 6, wall + 4]) cube([wall + 2, 12, 8]);
        // ventilation slots on the right end, next to the sensor
        for (i = [0 : 4])
            translate([outer[0] - wall - 1, 8 + i * 6, wall + 6]) cube([wall + 2, 3, 14]);
    }
    // four posts for the board's M3 mounting holes
    for (x = [wall + gap + 3.5, outer[0] - wall - gap - 3.5], y = [wall + gap + 3.5, outer[1] - wall - gap - 3.5])
        translate([x, y, wall]) difference() {
            cylinder(d = 7, h = 5, $fn = 32);
            cylinder(d = 2.8, h = 6, $fn = 32);   // the screw cuts its own thread
        }
}

module lid() {
    difference() {
        rounded_box(outer, lid_h);
        // window for the OLED
        translate([outer[0] / 2 - 13, outer[1] - wall - gap - 22, -1]) cube([26, 14, lid_h + 2]);
        // hole for the button
        translate([wall + gap + 12, wall + gap + 8, -1]) cylinder(d = 7, h = lid_h + 2, $fn = 32);
    }
    // a lip that fits inside the base
    translate([wall + 0.3, wall + 0.3, -2])
        difference() {
            rounded_box([outer[0] - 2 * wall - 0.6, outer[1] - 2 * wall - 0.6], 2);
            translate([1.5, 1.5, -1]) rounded_box([outer[0] - 2 * wall - 3.6, outer[1] - 2 * wall - 3.6], 4);
        }
}

base();
translate([0, outer[1] + 10, 0]) lid();
