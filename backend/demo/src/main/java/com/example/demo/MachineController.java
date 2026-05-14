package com.example.demo;

import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/machines")
@CrossOrigin
public class MachineController {

    private final MachineRepository repository;

    public MachineController(MachineRepository repository) {
        this.repository = repository;
    }

    @PostMapping("/data")
    public MachineData saveData(@RequestBody MachineData data) {
        return repository.save(data);
    }

    @GetMapping
    public List<MachineData> getAllData() {
        return repository.findAll();
    }
}