// TT07 clock PCB A4. ATtiny10 with the factory 8 MHz RC and /8 prescaler.
#include <stdint.h>
#ifndef HOST_TEST
#include <avr/io.h>
#include <avr/sleep.h>
#include <util/delay.h>
#define drive(v) (PORTB = (v))
#define wait_us(t) _delay_us(t)
#else
// Test translation unit supplies drive() and wait_us().
#endif

enum { SELECT_N = 1u << 0, INCREMENT = 1u << 1, ENABLE = 1u << 2 };

static void select_clock(void)
{
    drive(0);
#ifndef HOST_TEST
    DDRB = SELECT_N | INCREMENT | ENABLE; // Leave PB3 as RESET.
#endif
    wait_us(100000);  // Allow RESETB, power rails and Y1 to settle.
    drive(SELECT_N);
    wait_us(1000);
    for (uint16_t n = 0; n < 909; ++n) {
        drive(SELECT_N | INCREMENT);
        wait_us(100);
        drive(SELECT_N);
        wait_us(100);
    }
    drive(SELECT_N | ENABLE); // R7/C2 and U3 release the project's reset.
}

#ifndef HOST_TEST
int main(void)
{
    select_clock();
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    for (;;) sleep_cpu();  // Output latches hold the selection until reset.
}
#endif
