
# PostgreSQL Profile Monitoring System

## Overview

This project provides comprehensive monitoring and profiling capabilities for PostgreSQL databases using Grafana dashboards and pg_profile extension. It allows DBAs and developers to visualize and analyze various PostgreSQL performance metrics in real-time.

## Features

- Real-time monitoring of PostgreSQL metrics
- Comprehensive WAL (Write-Ahead Log) statistics
- Database-level performance metrics
- Transaction monitoring
- I/O performance analysis
- Statement execution statistics
- Buffer pool utilization
- Wait event analysis
- Session statistics
- Parallel query execution metrics

## Prerequisites

- PostgreSQL 12 or higher
- Grafana 8.0 or higher
- pg_profile extension installed on PostgreSQL server
- Access to PostgreSQL system catalogs
- Sufficient permissions to collect statistics

## Installation

### 1. PostgreSQL Configuration

```sql
-- Install pg_profile extension
CREATE EXTENSION pg_profile;

-- Configure statistics collection
ALTER SYSTEM SET shared_preload_libraries = 'pg_stat_statements,pg_profile';
ALTER SYSTEM SET pg_profile.track = 'all';
ALTER SYSTEM SET pg_profile.track_sample_interval = '10s';
```

### 2. Dashboard Setup

1. Clone this repository:
```bash
git clone https://github.com/yourusername/postgresql_profile.git
cd postgresql_profile
```

2. Import Grafana dashboard:
   - Navigate to Grafana UI
   - Click "+" > "Import"
   - Select `deploy/grafana/dashboards/pg_profile_visualization.json`

### 3. Data Source Configuration

1. Add PostgreSQL data source in Grafana:
   - Name: ProfileDB
   - Type: PostgreSQL
   - Host: Your database host
   - Database: Database with pg_profile extension
   - User: User with appropriate permissions
   - Password: Your password
   - SSL Mode: As required by your setup

## Dashboard Sections

### 1. Info Panel
- PostgreSQL version information
- Server identification
- Report generation capabilities

### 2. Cluster Statistics
- WAL generation rate
- Statement execution times
- Buffer hit ratios
- Transaction statistics

### 3. Database Sizes
- Individual database size tracking
- Total cluster size monitoring
- Size change trends

### 4. Transaction Monitoring
- Commits per second
- Rollbacks per second
- Active transactions
- Deadlock statistics

### 5. I/O Performance
- Read/write operations
- Buffer hit ratios
- Temporary file usage
- Block read/write statistics

### 6. WAL Analytics
- WAL generation rate
- Archiving statistics
- WAL file metrics
- Synchronization times

### 7. Statement Statistics
- Query execution times
- Planning vs execution time
- Statement I/O metrics
- Temporary file usage

### 8. Wait Event Analysis
- Wait event types
- Duration of waits
- Statement-level wait events
- System-wide wait statistics

## Usage

1. Select your ProfileDB data source
2. Choose the server to monitor
3. Adjust the time range as needed
4. Monitor different metrics across various panels

## Dashboard Variables

- `ProfileDB`: Data source selection
- `profile_servers`: Server selection
- `startid`: Sample range start
- `endid`: Sample range end
- `min_from`: Minimum time boundary
- `max_to`: Maximum time boundary

## Performance Considerations

- Adjust sample intervals based on server load
- Monitor dashboard refresh rate impact
- Consider retention policies for historical data
- Optimize query collection threshold

## Troubleshooting

### Common Issues

1. No Data Appearing
   - Check data source connection
   - Verify pg_profile extension is active
   - Confirm proper permissions

2. Missing Metrics
   - Ensure required PostgreSQL settings are enabled
   - Check pg_profile configuration
   - Verify statistics collector is running

3. Performance Impact
   - Adjust sampling intervals
   - Review collection thresholds
   - Monitor resource usage

## Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and feature requests, please create an issue in the GitHub repository.

## Acknowledgments

- PostgreSQL Community
- Grafana Labs
- Contributors to pg_profile extension

## Version History

- 1.0.0
  - Initial release
  - Basic monitoring capabilities
- 1.1.0
  - Added WAL analytics
  - Improved performance metrics
- 1.2.0
  - Added wait event analysis
  - Enhanced dashboard layout

## Best Practices

1. Monitoring Strategy
   - Regular baseline collection
   - Alert threshold configuration
   - Periodic performance review

2. Maintenance
   - Regular dashboard updates
   - Data retention management
   - Configuration optimization

3. Security
   - Proper permission management
   - Access control implementation
   - Secure credential storage

## Technical Details

### Metrics Collection

```sql
-- Example of collected metrics
SELECT * FROM pg_stat_database;
SELECT * FROM pg_stat_bgwriter;
SELECT * FROM pg_stat_statements;
```

### Configuration Parameters

```postgresql
pg_profile.track = 'all'
pg_profile.track_sample_interval = '10s'
pg_profile.retention_period = '7 days'
```

### Resource Requirements

- Minimum PostgreSQL Memory: 4GB
- Recommended CPU: 2+ cores
- Storage: Depends on retention period

## Related Documentation

- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Grafana Documentation](https://grafana.com/docs/)
- [pg_profile Extension](https://github.com/pg_profile/pg_profile)