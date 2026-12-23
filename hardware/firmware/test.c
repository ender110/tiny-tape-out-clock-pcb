// Validate physical PB[2:0] values and requested timing independently of AVR headers.
#include <assert.h>
#include <stdint.h>
#include <stdio.h>

static unsigned state, pulses;
static uint32_t elapsed;
static void wait_us(uint32_t dt) { elapsed += dt; }

static void drive(uint8_t port)
{
    if (!state) {
        assert(port == 0);
    } else if (state == 1) {
        assert(port == 1 && elapsed >= 100000);
    } else if (state == 1820) {
        assert(port == 5 && pulses == 909 && elapsed >= 100);
    } else if (state % 2 == 0) {
        assert(port == 3 && elapsed >= (state == 2 ? 1000u : 100u));
        ++pulses;
    } else {
        assert(port == 1 && elapsed >= 100);
    }
    elapsed = 0;
    ++state;
}

#define HOST_TEST
#include "selector.c"
int main(void)
{
    select_clock();
    assert(state == 1821);
    puts("PASS: reset, 909 increment pulses, enable");
}
