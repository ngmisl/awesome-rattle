// Plain Rust reference for the Rattle contracts in ../src/lib.rt.
// Same functions, runtime checks instead of proofs. This is what
// runs today; the .rt version is what a verified build would prove.

pub fn remaining(total: u32, paid: u32) -> u32 {
    assert!(paid <= total);
    total - paid
}

pub fn releasable(total: u32, paid: u32, amount: u32) -> bool {
    paid.checked_add(amount).map_or(false, |s| s <= total)
}

pub fn release(total: u32, paid: u32, amount: u32) -> u32 {
    assert!(releasable(total, paid, amount));
    paid + amount
}

fn main() {
    // Treppan-shaped numbers, minor units dropped: contract 1,150,000,
    // paid 483,000, next instalment 11,500.
    let (total, paid, instalment) = (1_150_000u32, 483_000u32, 11_500u32);
    println!("total={total} paid={paid} remaining={}", remaining(total, paid));
    println!("instalment {instalment} releasable={}", releasable(total, paid, instalment));
    println!("after release paid={}", release(total, paid, instalment));
    println!("overdraw 700,000 releasable={}", releasable(total, paid, 700_000));
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn invariant_holds() {
        for total in [0u32, 1, 100, 1_150_000] {
            for paid in [0u32, 1, 50, 483_000] {
                if paid <= total {
                    assert_eq!(remaining(total, paid) + paid, total);
                }
            }
        }
    }
    #[test]
    fn release_never_overdraws() {
        assert!(releasable(100, 90, 10));
        assert!(!releasable(100, 90, 11));
        assert!(!releasable(u32::MAX, u32::MAX, 1)); // overflow is not releasable
        assert_eq!(release(100, 90, 10), 100);
    }
}
