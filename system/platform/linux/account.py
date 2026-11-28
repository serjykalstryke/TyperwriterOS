from platform_linux.storage import run


def configure_account(target, username, password):
    root = str(target)
    home = f"/UserSpace/Home/{username}"

    if username != "writer":
        run(
            "chroot", root,
            "useradd",
            "--create-home",
            "--user-group",
            "--home-dir", home,
            "--skel", "/etc/skel",
            "--shell", "/bin/bash",
            "--groups", "audio,video,render,typewriter-network",
            username
        )

    run(
        "chroot", root, "chpasswd",
        input=f"{username}:{password}\n"
    )

    for directory in (
        "Applications",
        "Documents",
        "Downloads",
        "Pictures",
        "Music",
        "Videos",
        "Games"
    ):
        run(
            "chroot", root, "install",
            "-d",
            "-o", username,
            "-g", username,
            "-m", "0755",
            f"{home}/{directory}"
        )

    run(
        "chroot", root, "cp", "-a",
        "/etc/skel/Applications/Nord Write.app",
        f"{home}/Applications/"
    )

    run(
        "chroot", root, "chown", "-R",
        f"{username}:{username}",
        f"{home}/Applications/Nord Write.app"
    )

    config = target / "etc/cutefish-dm.conf"
    config.write_text(
        config.read_text().replace(
            "User=writer\n", f"User={username}\n"
        )
    )

    # Verify the installed account and shared User API.
    account = next(
        line.split(":")
        for line in (target / "etc/passwd").read_text().splitlines()
        if line.split(":")[0] == username
    )

    if account[5] != home:
        raise RuntimeError("Incorrect NordOS home directory.")

    run(
        "chroot",
        f"--userspec={account[2]}:{account[3]}",
        root,
        "env", f"HOME={home}",
        "/usr/local/bin/nord-user-api",
        "info", "nord-write"
    )
