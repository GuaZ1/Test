// 格式化工具

// 格式化日期
export const formatDate = (date, format = 'YYYY-MM-DD HH:mm') => {
  if (!date) return '';
  
  const d = new Date(date);
  const year = d.getFullYear();
  const month = String(d.getMonth() + 1).padStart(2, '0');
  const day = String(d.getDate()).padStart(2, '0');
  const hours = String(d.getHours()).padStart(2, '0');
  const minutes = String(d.getMinutes()).padStart(2, '0');
  const seconds = String(d.getSeconds()).padStart(2, '0');
  
  return format
    .replace('YYYY', year)
    .replace('MM', month)
    .replace('DD', day)
    .replace('HH', hours)
    .replace('mm', minutes)
    .replace('ss', seconds);
};

// 格式化数字（保留指定小数位）
export const formatNumber = (num, decimal = 2) => {
  if (typeof num !== 'number') return num;
  return num.toFixed(decimal);
};

// 格式化百分比
export const formatPercent = (num, decimal = 0) => {
  if (typeof num !== 'number') return num;
  return (num * 100).toFixed(decimal) + '%';
};

// 格式化时长（秒转为时分秒）
export const formatDuration = (seconds) => {
  if (typeof seconds !== 'number' || seconds < 0) return '0秒';
  
  const hours = Math.floor(seconds / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  const secs = seconds % 60;
  
  let result = '';
  if (hours > 0) result += `${hours}小时`;
  if (minutes > 0) result += `${minutes}分钟`;
  if (secs > 0) result += `${secs}秒`;
  
  return result || '0秒';
};

export default {
  date: formatDate,
  number: formatNumber,
  percent: formatPercent,
  duration: formatDuration
};
