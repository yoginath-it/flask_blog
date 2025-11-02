from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models import Post, Comment

blog_bp = Blueprint('blog', __name__)

@blog_bp.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    posts = Post.query.order_by(Post.created_at.desc()).paginate(page=page, per_page=5)
    return render_template('blog/index.html', posts=posts)


@blog_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']

        if not title or not content:
            flash('Title and content are required!', 'warning')
            return redirect(url_for('blog.create'))

        new_post = Post(title=title, content=content, author=current_user)
        db.session.add(new_post)
        db.session.commit()

        flash('Post created successfully!', 'success')
        return redirect(url_for('blog.index'))

    return render_template('blog/create.html')


@blog_bp.route('/edit/<int:post_id>', methods=['GET', 'POST'])
@login_required
def edit(post_id):
    post = Post.query.get_or_404(post_id)

    if post.author != current_user:
        flash('You are not authorized to edit this post.', 'danger')
        return redirect(url_for('blog.index'))

    if request.method == 'POST':
        post.title = request.form['title']
        post.content = request.form['content']
        db.session.commit()
        flash('Post updated successfully!', 'success')
        return redirect(url_for('blog.index'))

    return render_template('blog/edit.html', post=post)


@blog_bp.route('/delete/<int:post_id>')
@login_required
def delete(post_id):
    post = Post.query.get_or_404(post_id)

    if post.author != current_user:
        flash('You are not authorized to delete this post.', 'danger')
        return redirect(url_for('blog.index'))

    db.session.delete(post)
    db.session.commit()
    flash('Post deleted successfully!', 'info')
    return redirect(url_for('blog.index'))


@blog_bp.route('/search')
def search():
    query = request.args.get('q', '')
    page = request.args.get('page', 1, type=int)

    if query:
        posts = Post.query.filter(
            Post.title.ilike(f'%{query}%') | Post.content.ilike(f'%{query}%')
        ).order_by(Post.created_at.desc()).paginate(page=page, per_page=5)
    else:
        posts = Post.query.order_by(Post.created_at.desc()).paginate(page=page, per_page=5)
    if not posts.items:
        flash(f'No posts found for "{query}"', 'info')

    return render_template('blog/index.html', posts=posts, query=query)

@blog_bp.route('/comment/<int:post_id>', methods=['POST'])
@login_required
def comment(post_id):
    post = Post.query.get_or_404(post_id)
    content = request.form['content']
    if content:
        new_comment = Comment(content=content, user_id=current_user.id, post_id=post.id)
        db.session.add(new_comment)
        db.session.commit()
        flash('Comment added!', 'success')
    return redirect(url_for('blog.post_detail', post_id=post.id))



@blog_bp.route('/post/<int:post_id>')
def post_detail(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('blog/post_detail.html', post=post)
