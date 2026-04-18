// 本地存储封装

// 设置本地存储
export const setStorage = (key, value) => {
  try {
    const data = typeof value === 'object' ? JSON.stringify(value) : value;
    wx.setStorageSync(key, data);
    return true;
  } catch (error) {
    console.error('设置本地存储失败:', error);
    return false;
  }
};

// 获取本地存储
export const getStorage = (key, defaultValue = null) => {
  try {
    const data = wx.getStorageSync(key);
    if (data === '') return defaultValue;
    try {
      return JSON.parse(data);
    } catch {
      return data;
    }
  } catch (error) {
    console.error('获取本地存储失败:', error);
    return defaultValue;
  }
};

// 删除本地存储
export const removeStorage = (key) => {
  try {
    wx.removeStorageSync(key);
    return true;
  } catch (error) {
    console.error('删除本地存储失败:', error);
    return false;
  }
};

// 清空本地存储
export const clearStorage = () => {
  try {
    wx.clearStorageSync();
    return true;
  } catch (error) {
    console.error('清空本地存储失败:', error);
    return false;
  }
};

export default {
  set: setStorage,
  get: getStorage,
  remove: removeStorage,
  clear: clearStorage
};
