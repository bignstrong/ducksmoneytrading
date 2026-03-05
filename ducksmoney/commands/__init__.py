# flake8: noqa: F401
"""
Commands module.
Contains all start-commands, subcommands and CLI Interface creation.

Note: Be careful with file-scoped imports in these subfiles.
    as they are parsed on startup, nothing containing optional modules should be loaded.
"""

from ducksmoney.commands.analyze_commands import start_analysis_entries_exits
from ducksmoney.commands.arguments import Arguments
from ducksmoney.commands.build_config_commands import start_new_config, start_show_config
from ducksmoney.commands.data_commands import (
    start_convert_data,
    start_convert_trades,
    start_download_data,
    start_list_data,
    start_list_trades_data,
)
from ducksmoney.commands.db_commands import start_convert_db
from ducksmoney.commands.deploy_commands import (
    start_create_userdir,
    start_install_ui,
    start_new_strategy,
)
from ducksmoney.commands.hyperopt_commands import start_hyperopt_list, start_hyperopt_show
from ducksmoney.commands.list_commands import (
    start_list_exchanges,
    start_list_freqAI_models,
    start_list_hyperopt_loss_functions,
    start_list_markets,
    start_list_strategies,
    start_list_timeframes,
    start_show_trades,
)
from ducksmoney.commands.optimize_commands import (
    start_backtesting,
    start_backtesting_show,
    start_edge,
    start_hyperopt,
    start_lookahead_analysis,
    start_recursive_analysis,
)
from ducksmoney.commands.pairlist_commands import start_test_pairlist
from ducksmoney.commands.plot_commands import start_plot_dataframe, start_plot_profit
from ducksmoney.commands.strategy_utils_commands import start_strategy_update
from ducksmoney.commands.trade_commands import start_trading
from ducksmoney.commands.webserver_commands import start_webserver
