"""
Base provider adapter for web applications.
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Any
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from ..llm_mock import Task, TaskType




class BaseProviderAdapter(ABC):
    """
    Abstract base class for provider adapters.
    
    All provider adapters must inherit from this class and implement
    the required methods for consistent behavior.
    """
    
    def __init__(self, driver: Optional[webdriver.Remote] = None):
        """
        Initialize the base adapter.
        
        Args:
            driver: Selenium WebDriver instance. If None, one will be created.
        """
        self.driver = driver
        self.wait_timeout = 10
        self.is_logged_in = False
        self.current_url = None
        
        if self.driver is None:
            self._setup_driver()
    
    @abstractmethod
    def get_provider_name(self) -> str:
        """Return the name of the provider."""
        pass
    
    @abstractmethod
    def get_login_url(self) -> str:
        """Return the login URL for the provider."""
        pass
    
    @abstractmethod
    def get_main_url(self) -> str:
        """Return the main application URL after login."""
        pass
    
    @abstractmethod
    def login(self, username: str, password: str) -> bool:
        """
        Log in to the provider.
        
        Args:
            username: Username or email
            password: Password or app password
            
        Returns:
            True if login successful, False otherwise
        """
        pass
    
    @abstractmethod
    def logout(self) -> bool:
        """
        Log out from the provider.
        
        Returns:
            True if logout successful, False otherwise
        """
        pass
    
    def execute_task(self, task: Task) -> bool:
        """
        Execute a task using the appropriate method.
        
        Args:
            task: Task object to execute
            
        Returns:
            True if task executed successfully, False otherwise
        """
        try:
            if task.task_type == TaskType.LOGIN:
                return self._handle_login_task(task)
            elif task.task_type == TaskType.NAVIGATE:
                return self._handle_navigation_task(task)
            elif task.task_type == TaskType.COMPOSE:
                return self._handle_compose_task(task)
            elif task.task_type == TaskType.SEARCH:
                return self._handle_search_task(task)
            elif task.task_type == TaskType.EXTRACT:
                return self._handle_extract_task(task)
            elif task.task_type == TaskType.CLICK:
                return self._handle_click_task(task)
            elif task.task_type == TaskType.TYPE:
                return self._handle_type_task(task)
            elif task.task_type == TaskType.WAIT:
                return self._handle_wait_task(task)
            else:
                print(f"Unsupported task type: {task.task_type}")
                return False
        except Exception as e:
            print(f"Error executing task {task.task_type}: {str(e)}")
            return False
    
def _setup_driver(self):
    """Set up the WebDriver with appropriate options."""
    try:
        from selenium.webdriver.chrome.service import Service
        from selenium.webdriver.chrome.options import Options
        from webdriver_manager.chrome import ChromeDriverManager

        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")

        # Uncomment for headless mode if needed
        # chrome_options.add_argument("--headless")

        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.driver.implicitly_wait(5)

    except Exception as e:
        print(f"Failed to setup Chrome driver: {e}")
        # Fallback to Firefox
        try:
            from selenium.webdriver.firefox.service import Service
            from selenium.webdriver.firefox.options import Options
            from webdriver_manager.firefox import GeckoDriverManager

            firefox_options = Options()
            firefox_options.add_argument("--width=1920")
            firefox_options.add_argument("--height=1080")

            service = Service(GeckoDriverManager().install())
            self.driver = webdriver.Firefox(service=service, options=firefox_options)
            self.driver.implicitly_wait(5)

        except Exception as e2:
            print(f"Failed to setup Firefox driver: {e2}")
            raise RuntimeError("No suitable WebDriver could be initialized")

    
    def _wait_for_element(self, by: By, value: str, timeout: int = None) -> Optional[Any]:
        """
        Wait for an element to be present on the page.
        
        Args:
            by: Selenium locator strategy
            value: Locator value
            timeout: Timeout in seconds (uses default if None)
            
        Returns:
            WebElement if found, None if timeout
        """
        timeout = timeout or self.wait_timeout
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, value))
            )
            return element
        except TimeoutException:
            print(f"Timeout waiting for element: {by}={value}")
            return None
    
    def _wait_for_element_clickable(self, by: By, value: str, timeout: int = None) -> Optional[Any]:
        """
        Wait for an element to be clickable.
        
        Args:
            by: Selenium locator strategy
            value: Locator value
            timeout: Timeout in seconds (uses default if None)
            
        Returns:
            WebElement if clickable, None if timeout
        """
        timeout = timeout or self.wait_timeout
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable((by, value))
            )
            return element
        except TimeoutException:
            print(f"Timeout waiting for clickable element: {by}={value}")
            return None
    
    def _safe_click(self, element) -> bool:
        """
        Safely click an element with error handling.
        
        Args:
            element: WebElement to click
            
        Returns:
            True if click successful, False otherwise
        """
        try:
            element.click()
            return True
        except Exception as e:
            print(f"Error clicking element: {str(e)}")
            return False
    
    def _safe_type(self, element, text: str) -> bool:
        """
        Safely type text into an element with error handling.
        
        Args:
            element: WebElement to type into
            text: Text to type
            
        Returns:
            True if typing successful, False otherwise
        """
        try:
            element.clear()
            element.send_keys(text)
            return True
        except Exception as e:
            print(f"Error typing text: {str(e)}")
            return False
    
    def _handle_login_task(self, task: Task) -> bool:
        """Handle login tasks. Override in subclasses."""
        print(f"Login task not implemented for {self.get_provider_name()}")
        return False
    
    def _handle_navigation_task(self, task: Task) -> bool:
        """Handle navigation tasks. Override in subclasses."""
        print(f"Navigation task not implemented for {self.get_provider_name()}")
        return False
    
    def _handle_compose_task(self, task: Task) -> bool:
        """Handle compose tasks. Override in subclasses."""
        print(f"Compose task not implemented for {self.get_provider_name()}")
        return False
    
    def _handle_search_task(self, task: Task) -> bool:
        """Handle search tasks. Override in subclasses."""
        print(f"Search task not implemented for {self.get_provider_name()}")
        return False
    
    def _handle_extract_task(self, task: Task) -> bool:
        """Handle extract tasks. Override in subclasses."""
        print(f"Extract task not implemented for {self.get_provider_name()}")
        return False
    
    def _handle_click_task(self, task: Task) -> bool:
        """Handle click tasks."""
        try:
            element = self._wait_for_element_clickable(By.CSS_SELECTOR, task.target)
            if element:
                return self._safe_click(element)
            return False
        except Exception as e:
            print(f"Error in click task: {str(e)}")
            return False
    
    def _handle_type_task(self, task: Task) -> bool:
        """Handle type tasks."""
        try:
            element = self._wait_for_element(By.CSS_SELECTOR, task.target)
            if element and task.value:
                return self._safe_type(element, task.value)
            return False
        except Exception as e:
            print(f"Error in type task: {str(e)}")
            return False
    
    def _handle_wait_task(self, task: Task) -> bool:
        """Handle wait tasks."""
        try:
            import time
            wait_time = int(task.value) if task.value else 5
            time.sleep(wait_time)
            return True
        except Exception as e:
            print(f"Error in wait task: {str(e)}")
            return False
    
    def close(self):
        """Close the WebDriver and clean up resources."""
        if self.driver:
            try:
                self.driver.quit()
            except Exception as e:
                print(f"Error closing driver: {str(e)}")
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()

