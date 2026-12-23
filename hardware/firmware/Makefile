FLAGS = -Os -std=gnu11 -Wall -Wextra -Werror
.PHONY: all test
all: build/selector.hex
build:
	mkdir -p build
build/selector.elf: selector.c | build
	avr-gcc $(FLAGS) -mmcu=attiny10 -DF_CPU=1000000UL $< -o $@
	avr-size $@
build/selector.hex: build/selector.elf
	avr-objcopy -O ihex -R .eeprom $< $@
test: test.c selector.c | build
	$(CC) $(FLAGS) test.c -o build/test
	./build/test
