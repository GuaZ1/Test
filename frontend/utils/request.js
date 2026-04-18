// 网络请求封装
const baseUrl = 'http://localhost:8080/api';

const request = (url, method, data) => {
  return new Promise((resolve, reject) => {
    wx.showLoading({
      title: '加载中...',
      mask: true
    });
    
    wx.request({
      url: baseUrl + url,
      method: method,
      data: data,
      header: {
        'Content-Type': 'application/json'
      },
      success: (res) => {
        wx.hideLoading();
        if (res.statusCode === 200) {
          resolve(res.data);
        } else {
          wx.showToast({
            title: '请求失败',
            icon: 'none'
          });
          reject(res);
        }
      },
      fail: (err) => {
        wx.hideLoading();
        wx.showToast({
          title: '网络错误',
          icon: 'none'
        });
        reject(err);
      }
    });
  });
};

// GET请求
export const get = (url, data) => {
  return request(url, 'GET', data);
};

// POST请求
export const post = (url, data) => {
  return request(url, 'POST', data);
};

// PUT请求
export const put = (url, data) => {
  return request(url, 'PUT', data);
};

// DELETE请求
export const del = (url, data) => {
  return request(url, 'DELETE', data);
};

export default {
  get,
  post,
  put,
  delete: del
};
