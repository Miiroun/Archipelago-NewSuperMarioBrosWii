use pyo3::prelude::*;
use brres::*;


#[pyclass]
struct PythonArchive {
    archive : brres::Archive,
    file_name : String,
    file_path : String,
}

#[pymethods]
impl PythonArchive {
    #[new]
    fn new(file_name : String,file_path : String) -> Self {
        let archive = brres::Archive::from_path(&file_path).unwrap();
        Self{archive, file_name, file_path}
    }

    fn __str__(&self) -> String {
        self.file_name.to_string()
    }

    fn __repr__(&self) -> String {
        self.__str__()
    }
}


/// A Python module implemented in Rust.
#[pymodule]
mod brres_rust_to_python {
    use pyo3::prelude::*;

    #[pymodule_export]
    use super::PythonArchive;

    /*
    impl pyo3::IntoPyObject<'_> for PythonArchive {
        fn into_pyobject(self, py: Python<'py>) -> Result<Self::Output, Self::Error> {

        }
    }

    impl pyo3::PyClass for PythonArchive {
        fn bar(&self) {}
    }
    */

    #[pyfunction]
    fn read_archive(file_name : String, file_path : String) -> PyResult<PythonArchive> {
        let archive = PythonArchive::new(file_name,file_path);
        Ok(archive)
    }

    
    #[pyfunction]
    fn compress_archive(archive : &PythonArchive) {
       let buf = archive.archive.write_path(archive.file_path.clone()).unwrap();
    }
    

}


// maybe give up on moving archive to python land, instead do the magic in rust
