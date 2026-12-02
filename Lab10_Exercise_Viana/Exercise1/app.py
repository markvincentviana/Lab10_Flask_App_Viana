@app.route('/delete-student/<int:id>')
@login_required
def delete_student(id):
    if current_user.role != 'admin':
        flash("Only admins can delete students.")
        return redirect(url_for('students'))
    
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('students'))