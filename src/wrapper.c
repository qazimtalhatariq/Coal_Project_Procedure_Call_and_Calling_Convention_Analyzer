#include <stdint.h>
#include <stdio.h>

// Assembly functions (NASM se aayenge)
extern uint64_t get_rsp(void);
extern int check_stack_alignment(uint64_t rsp_value);
extern int check_callee_saved(uint64_t saved_mask, uint64_t used_mask);

// C wrapper: alignment check karo current stack ka
int c_check_alignment(void) {
    uint64_t rsp = get_rsp();
    return check_stack_alignment(rsp);
}

// C wrapper: callee-saved check
int c_check_callee_saved(uint64_t saved_mask, uint64_t used_mask) {
    return check_callee_saved(saved_mask, used_mask);
}

// Standalone test
int main(void) {
    uint64_t rsp = get_rsp();
    printf("Current RSP: 0x%lx\n", rsp);
    printf("Stack aligned (16-byte): %d\n", check_stack_alignment(rsp));

    // Test callee-saved masks
    // Example: RBX (bit 0) used=1, saved=0 -> should return 0 (clobber)
    uint64_t saved = 0;
    uint64_t used = 1;
    printf("Callee-saved check (used=1, saved=0): %d (0=clobber)\n",
           check_callee_saved(saved, used));

    // Example: RBX used=1, saved=1 -> should return 1 (safe)
    saved = 1;
    used = 1;
    printf("Callee-saved check (used=1, saved=1): %d (1=safe)\n",
           check_callee_saved(saved, used));

    return 0;
}
