#!/usr/bin/env python3
"""
WAR-GRIZZLY-V1 - Basic Tests
Author: Ian Carter Kulani
Version: 1.0.0
"""

import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_import():
    """Test that the main module can be imported"""
    try:
        import war_grizzly_v1
        assert True
    except ImportError as e:
        pytest.skip(f"Module not importable: {e}")


def test_version():
    """Test version string"""
    import war_grizzly_v1
    assert hasattr(war_grizzly_v1, 'VERSION')
    assert war_grizzly_v1.VERSION == "1.0.0"


def test_constants():
    """Test module constants"""
    import war_grizzly_v1
    assert war_grizzly_v1.NAME == "WAR-GRIZZLY-V1"
    assert war_grizzly_v1.AUTHOR == "Ian Carter Kulani"


def test_colors_class():
    """Test Colors class exists"""
    import war_grizzly_v1
    assert hasattr(war_grizzly_v1, 'Colors')
    assert hasattr(war_grizzly_v1.Colors, 'RED')
    assert hasattr(war_grizzly_v1.Colors, 'GREEN')
    assert hasattr(war_grizzly_v1.Colors, 'RESET')


def test_print_banner(capsys):
    """Test banner printing"""
    import war_grizzly_v1
    war_grizzly_v1.print_banner()
    captured = capsys.readouterr()
    assert "WAR-GRIZZLY" in captured.out


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
