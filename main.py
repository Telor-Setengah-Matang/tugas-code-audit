def calculate_total_score(assignments, midterm, final_exam):
    """Menghitung total nilai dari tiga komponen."""
    return assignments + midterm + final_exam

def display_graduation_status(total_score):
    """Menentukan status kelulusan berdasarkan ambang batas nilai."""
    PASSING_THRESHOLD = 210  # Contoh: Minimal total 210 untuk lulus
    
    if total_score >= PASSING_THRESHOLD:
        print(f"Total: {total_score} | Status: LULUS")
    else:
        print(f"Total: {total_score} | Status: GAGAL")

def main():
    # Data mahasiswa 1
    score_1 = calculate_total_score(80, 70, 90)
    display_graduation_status(score_1)

    # Data mahasiswa 2
    score_2 = calculate_total_score(50, 50, 50)
    display_graduation_status(score_2)

if __name__ == "__main__":
    main()
