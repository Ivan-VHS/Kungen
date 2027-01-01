#ifndef IVHS_KUNGEN_ZIG_H
#define IVHS_KUNGEN_ZIG_H
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
/* ABI v1: 0 success, 1 null output, 2 invalid or out-of-bounds range. */
uint32_t ivhs_kungen_zig_abi_version(void);
uint8_t ivhs_kungen_validate_lesson_span(uint64_t first, uint64_t count, uint64_t total, uint64_t *out_end);
#ifdef __cplusplus
}
#endif
#endif
