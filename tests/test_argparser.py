import pytest
from steamctl.argparser import generate_parser, register_command, _subcommands


class TestGenerateParser:
    def test_pre_parser(self):
        parser = generate_parser(pre=True)
        assert parser is not None

    def test_full_parser(self):
        parser = generate_parser()
        assert parser is not None

    def test_version_arg(self):
        parser = generate_parser(pre=True)
        with pytest.raises(SystemExit):
            parser.parse_args(["--version"])

    def test_log_level_default(self):
        parser = generate_parser(pre=True)
        args, _ = parser.parse_known_args([])
        assert args.log_level == "info"

    def test_log_level_env_var(self, monkeypatch):
        monkeypatch.setenv('STEAMCTL_LOGLEVEL', 'debug')
        parser = generate_parser(pre=True)
        args, _ = parser.parse_known_args([])
        assert args.log_level == "debug"

    def test_log_level_invalid_choice(self):
        parser = generate_parser(pre=True)
        with pytest.raises(SystemExit):
            parser.parse_args(["--log_level", "verbose"])


class TestRegisterCommand:
    def test_register_function_requires_name(self):
        with pytest.raises(ValueError):
            register_command(lambda: None)

    def test_register_duplicate(self):
        @register_command("test_dup_cmd_xyz")
        def cmd():
            pass
        with pytest.raises(ValueError):
            @register_command("test_dup_cmd_xyz")
            def cmd2():
                pass

    def test_register_success(self):
        @register_command("test_success_cmd_xyz")
        def cmd(sp):
            pass
        assert "test_success_cmd_xyz" in _subcommands
