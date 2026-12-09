#include <stddef.h>
#include "ctest.h"
#include "counters.h"

int main(void) {
    CHECK("a and b at least 64 bytes apart", offsetof(counters_good, b) - offsetof(counters_good, a) >= 64);
    CHECK("struct aligned to 64", alignof(counters_good) >= 64);
    CT_DONE();
}
