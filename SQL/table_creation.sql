CREATE DATABASE capstone_db;

use capstone_db;



CREATE TABLE Majors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);


CREATE TABLE Students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
   	aua_id VARCHAR(20) UNIQUE NOT NULL,
    gender ENUM('Male', 'Female', 'Other') NOT NULL,
    email VARCHAR(100) UNIQUE,
    major_id INT,
    FOREIGN KEY (major_id) REFERENCES Majors(id)
);



CREATE TABLE Instructor (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL
);



CREATE TABLE Courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    subject_code VARCHAR(20) NOT NULL,
    course_code VARCHAR(20) NOT NULL,
    course_title VARCHAR(100) NOT NULL,
    room_number VARCHAR(20),
    reg_seats INT,
    instructor_id INT,
    day_of_week ENUM('MWF', 'TTh') NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    FOREIGN KEY (instructor_id) REFERENCES Instructor(id)
);




CREATE TABLE Enrollments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    UNIQUE (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES Students(id),
    FOREIGN KEY (course_id) REFERENCES Courses(id)
);


CREATE TABLE Attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    date DATE NOT NULL,
    status ENUM('P', 'A') NOT NULL,
    UNIQUE (student_id, course_id, date),
    FOREIGN KEY (student_id) REFERENCES Students(id),
    FOREIGN KEY (course_id) REFERENCES Courses(id)
);


CREATE TABLE Embeddings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    component_1 FLOAT NOT NULL, component_2 FLOAT NOT NULL, component_3 FLOAT NOT NULL, component_4 FLOAT NOT NULL,
    component_5 FLOAT NOT NULL, component_6 FLOAT NOT NULL, component_7 FLOAT NOT NULL, component_8 FLOAT NOT NULL,
    component_9 FLOAT NOT NULL, component_10 FLOAT NOT NULL, component_11 FLOAT NOT NULL, component_12 FLOAT NOT NULL,
    component_13 FLOAT NOT NULL, component_14 FLOAT NOT NULL, component_15 FLOAT NOT NULL, component_16 FLOAT NOT NULL,
    component_17 FLOAT NOT NULL, component_18 FLOAT NOT NULL, component_19 FLOAT NOT NULL, component_20 FLOAT NOT NULL,
    component_21 FLOAT NOT NULL, component_22 FLOAT NOT NULL, component_23 FLOAT NOT NULL, component_24 FLOAT NOT NULL,
    component_25 FLOAT NOT NULL, component_26 FLOAT NOT NULL, component_27 FLOAT NOT NULL, component_28 FLOAT NOT NULL,
    component_29 FLOAT NOT NULL, component_30 FLOAT NOT NULL, component_31 FLOAT NOT NULL, component_32 FLOAT NOT NULL,
    component_33 FLOAT NOT NULL, component_34 FLOAT NOT NULL, component_35 FLOAT NOT NULL, component_36 FLOAT NOT NULL,
    component_37 FLOAT NOT NULL, component_38 FLOAT NOT NULL, component_39 FLOAT NOT NULL, component_40 FLOAT NOT NULL,
    component_41 FLOAT NOT NULL, component_42 FLOAT NOT NULL, component_43 FLOAT NOT NULL, component_44 FLOAT NOT NULL,
    component_45 FLOAT NOT NULL, component_46 FLOAT NOT NULL, component_47 FLOAT NOT NULL, component_48 FLOAT NOT NULL,
    component_49 FLOAT NOT NULL, component_50 FLOAT NOT NULL, component_51 FLOAT NOT NULL, component_52 FLOAT NOT NULL,
    component_53 FLOAT NOT NULL, component_54 FLOAT NOT NULL, component_55 FLOAT NOT NULL, component_56 FLOAT NOT NULL,
    component_57 FLOAT NOT NULL, component_58 FLOAT NOT NULL, component_59 FLOAT NOT NULL, component_60 FLOAT NOT NULL,
    component_61 FLOAT NOT NULL, component_62 FLOAT NOT NULL, component_63 FLOAT NOT NULL, component_64 FLOAT NOT NULL,
    component_65 FLOAT NOT NULL, component_66 FLOAT NOT NULL, component_67 FLOAT NOT NULL, component_68 FLOAT NOT NULL,
    component_69 FLOAT NOT NULL, component_70 FLOAT NOT NULL, component_71 FLOAT NOT NULL, component_72 FLOAT NOT NULL,
    component_73 FLOAT NOT NULL, component_74 FLOAT NOT NULL, component_75 FLOAT NOT NULL, component_76 FLOAT NOT NULL,
    component_77 FLOAT NOT NULL, component_78 FLOAT NOT NULL, component_79 FLOAT NOT NULL, component_80 FLOAT NOT NULL,
    component_81 FLOAT NOT NULL, component_82 FLOAT NOT NULL, component_83 FLOAT NOT NULL, component_84 FLOAT NOT NULL,
    component_85 FLOAT NOT NULL, component_86 FLOAT NOT NULL, component_87 FLOAT NOT NULL, component_88 FLOAT NOT NULL,
    component_89 FLOAT NOT NULL, component_90 FLOAT NOT NULL, component_91 FLOAT NOT NULL, component_92 FLOAT NOT NULL,
    component_93 FLOAT NOT NULL, component_94 FLOAT NOT NULL, component_95 FLOAT NOT NULL, component_96 FLOAT NOT NULL,
    component_97 FLOAT NOT NULL, component_98 FLOAT NOT NULL, component_99 FLOAT NOT NULL, component_100 FLOAT NOT NULL,
    component_101 FLOAT NOT NULL, component_102 FLOAT NOT NULL, component_103 FLOAT NOT NULL, component_104 FLOAT NOT NULL,
    component_105 FLOAT NOT NULL, component_106 FLOAT NOT NULL, component_107 FLOAT NOT NULL, component_108 FLOAT NOT NULL,
    component_109 FLOAT NOT NULL, component_110 FLOAT NOT NULL, component_111 FLOAT NOT NULL, component_112 FLOAT NOT NULL,
    component_113 FLOAT NOT NULL, component_114 FLOAT NOT NULL, component_115 FLOAT NOT NULL, component_116 FLOAT NOT NULL,
    component_117 FLOAT NOT NULL, component_118 FLOAT NOT NULL, component_119 FLOAT NOT NULL, component_120 FLOAT NOT NULL,
    component_121 FLOAT NOT NULL, component_122 FLOAT NOT NULL, component_123 FLOAT NOT NULL, component_124 FLOAT NOT NULL,
    component_125 FLOAT NOT NULL, component_126 FLOAT NOT NULL, component_127 FLOAT NOT NULL, component_128 FLOAT NOT NULL,
    component_129 FLOAT NOT NULL, component_130 FLOAT NOT NULL, component_131 FLOAT NOT NULL, component_132 FLOAT NOT NULL,
    component_133 FLOAT NOT NULL, component_134 FLOAT NOT NULL, component_135 FLOAT NOT NULL, component_136 FLOAT NOT NULL,
    component_137 FLOAT NOT NULL, component_138 FLOAT NOT NULL, component_139 FLOAT NOT NULL, component_140 FLOAT NOT NULL,
    component_141 FLOAT NOT NULL, component_142 FLOAT NOT NULL, component_143 FLOAT NOT NULL, component_144 FLOAT NOT NULL,
    component_145 FLOAT NOT NULL, component_146 FLOAT NOT NULL, component_147 FLOAT NOT NULL, component_148 FLOAT NOT NULL,
    component_149 FLOAT NOT NULL, component_150 FLOAT NOT NULL, component_151 FLOAT NOT NULL, component_152 FLOAT NOT NULL,
    component_153 FLOAT NOT NULL, component_154 FLOAT NOT NULL, component_155 FLOAT NOT NULL, component_156 FLOAT NOT NULL,
    component_157 FLOAT NOT NULL, component_158 FLOAT NOT NULL, component_159 FLOAT NOT NULL, component_160 FLOAT NOT NULL,
    component_161 FLOAT NOT NULL, component_162 FLOAT NOT NULL, component_163 FLOAT NOT NULL, component_164 FLOAT NOT NULL,
    component_165 FLOAT NOT NULL, component_166 FLOAT NOT NULL, component_167 FLOAT NOT NULL, component_168 FLOAT NOT NULL,
    component_169 FLOAT NOT NULL, component_170 FLOAT NOT NULL, component_171 FLOAT NOT NULL, component_172 FLOAT NOT NULL,
    component_173 FLOAT NOT NULL, component_174 FLOAT NOT NULL, component_175 FLOAT NOT NULL, component_176 FLOAT NOT NULL,
    component_177 FLOAT NOT NULL, component_178 FLOAT NOT NULL, component_179 FLOAT NOT NULL, component_180 FLOAT NOT NULL,
    component_181 FLOAT NOT NULL, component_182 FLOAT NOT NULL, component_183 FLOAT NOT NULL, component_184 FLOAT NOT NULL,
    component_185 FLOAT NOT NULL, component_186 FLOAT NOT NULL, component_187 FLOAT NOT NULL, component_188 FLOAT NOT NULL,
    component_189 FLOAT NOT NULL, component_190 FLOAT NOT NULL, component_191 FLOAT NOT NULL, component_192 FLOAT NOT NULL,
    component_193 FLOAT NOT NULL, component_194 FLOAT NOT NULL, component_195 FLOAT NOT NULL, component_196 FLOAT NOT NULL,
    component_197 FLOAT NOT NULL, component_198 FLOAT NOT NULL, component_199 FLOAT NOT NULL, component_200 FLOAT NOT NULL,
    component_201 FLOAT NOT NULL, component_202 FLOAT NOT NULL, component_203 FLOAT NOT NULL, component_204 FLOAT NOT NULL,
    component_205 FLOAT NOT NULL, component_206 FLOAT NOT NULL, component_207 FLOAT NOT NULL, component_208 FLOAT NOT NULL,
    component_209 FLOAT NOT NULL, component_210 FLOAT NOT NULL, component_211 FLOAT NOT NULL, component_212 FLOAT NOT NULL,
    component_213 FLOAT NOT NULL, component_214 FLOAT NOT NULL, component_215 FLOAT NOT NULL, component_216 FLOAT NOT NULL,
    component_217 FLOAT NOT NULL, component_218 FLOAT NOT NULL, component_219 FLOAT NOT NULL, component_220 FLOAT NOT NULL,
    component_221 FLOAT NOT NULL, component_222 FLOAT NOT NULL, component_223 FLOAT NOT NULL, component_224 FLOAT NOT NULL,
    component_225 FLOAT NOT NULL, component_226 FLOAT NOT NULL, component_227 FLOAT NOT NULL, component_228 FLOAT NOT NULL,
    component_229 FLOAT NOT NULL, component_230 FLOAT NOT NULL, component_231 FLOAT NOT NULL, component_232 FLOAT NOT NULL,
    component_233 FLOAT NOT NULL, component_234 FLOAT NOT NULL, component_235 FLOAT NOT NULL, component_236 FLOAT NOT NULL,
    component_237 FLOAT NOT NULL, component_238 FLOAT NOT NULL, component_239 FLOAT NOT NULL, component_240 FLOAT NOT NULL,
    component_241 FLOAT NOT NULL, component_242 FLOAT NOT NULL, component_243 FLOAT NOT NULL, component_244 FLOAT NOT NULL,
    component_245 FLOAT NOT NULL, component_246 FLOAT NOT NULL, component_247 FLOAT NOT NULL, component_248 FLOAT NOT NULL,
    component_249 FLOAT NOT NULL, component_250 FLOAT NOT NULL, component_251 FLOAT NOT NULL, component_252 FLOAT NOT NULL,
    component_253 FLOAT NOT NULL, component_254 FLOAT NOT NULL, component_255 FLOAT NOT NULL, component_256 FLOAT NOT NULL,
    component_257 FLOAT NOT NULL, component_258 FLOAT NOT NULL, component_259 FLOAT NOT NULL, component_260 FLOAT NOT NULL,
    component_261 FLOAT NOT NULL, component_262 FLOAT NOT NULL, component_263 FLOAT NOT NULL, component_264 FLOAT NOT NULL,
    component_265 FLOAT NOT NULL, component_266 FLOAT NOT NULL, component_267 FLOAT NOT NULL, component_268 FLOAT NOT NULL,
    component_269 FLOAT NOT NULL, component_270 FLOAT NOT NULL, component_271 FLOAT NOT NULL, component_272 FLOAT NOT NULL,
    component_273 FLOAT NOT NULL, component_274 FLOAT NOT NULL, component_275 FLOAT NOT NULL, component_276 FLOAT NOT NULL,
    component_277 FLOAT NOT NULL, component_278 FLOAT NOT NULL, component_279 FLOAT NOT NULL, component_280 FLOAT NOT NULL,
    component_281 FLOAT NOT NULL, component_282 FLOAT NOT NULL, component_283 FLOAT NOT NULL, component_284 FLOAT NOT NULL,
    component_285 FLOAT NOT NULL, component_286 FLOAT NOT NULL, component_287 FLOAT NOT NULL, component_288 FLOAT NOT NULL,
    component_289 FLOAT NOT NULL, component_290 FLOAT NOT NULL, component_291 FLOAT NOT NULL, component_292 FLOAT NOT NULL,
    component_293 FLOAT NOT NULL, component_294 FLOAT NOT NULL, component_295 FLOAT NOT NULL, component_296 FLOAT NOT NULL,
    component_297 FLOAT NOT NULL, component_298 FLOAT NOT NULL, component_299 FLOAT NOT NULL, component_300 FLOAT NOT NULL,
    component_301 FLOAT NOT NULL, component_302 FLOAT NOT NULL, component_303 FLOAT NOT NULL, component_304 FLOAT NOT NULL,
    component_305 FLOAT NOT NULL, component_306 FLOAT NOT NULL, component_307 FLOAT NOT NULL, component_308 FLOAT NOT NULL,
    component_309 FLOAT NOT NULL, component_310 FLOAT NOT NULL, component_311 FLOAT NOT NULL, component_312 FLOAT NOT NULL,
    component_313 FLOAT NOT NULL, component_314 FLOAT NOT NULL, component_315 FLOAT NOT NULL, component_316 FLOAT NOT NULL,
    component_317 FLOAT NOT NULL, component_318 FLOAT NOT NULL, component_319 FLOAT NOT NULL, component_320 FLOAT NOT NULL,
    component_321 FLOAT NOT NULL, component_322 FLOAT NOT NULL, component_323 FLOAT NOT NULL, component_324 FLOAT NOT NULL,
    component_325 FLOAT NOT NULL, component_326 FLOAT NOT NULL, component_327 FLOAT NOT NULL, component_328 FLOAT NOT NULL,
    component_329 FLOAT NOT NULL, component_330 FLOAT NOT NULL, component_331 FLOAT NOT NULL, component_332 FLOAT NOT NULL,
    component_333 FLOAT NOT NULL, component_334 FLOAT NOT NULL, component_335 FLOAT NOT NULL, component_336 FLOAT NOT NULL,
    component_337 FLOAT NOT NULL, component_338 FLOAT NOT NULL, component_339 FLOAT NOT NULL, component_340 FLOAT NOT NULL,
    component_341 FLOAT NOT NULL, component_342 FLOAT NOT NULL, component_343 FLOAT NOT NULL, component_344 FLOAT NOT NULL,
    component_345 FLOAT NOT NULL, component_346 FLOAT NOT NULL, component_347 FLOAT NOT NULL, component_348 FLOAT NOT NULL,
    component_349 FLOAT NOT NULL, component_350 FLOAT NOT NULL, component_351 FLOAT NOT NULL, component_352 FLOAT NOT NULL,
    component_353 FLOAT NOT NULL, component_354 FLOAT NOT NULL, component_355 FLOAT NOT NULL, component_356 FLOAT NOT NULL,
    component_357 FLOAT NOT NULL, component_358 FLOAT NOT NULL, component_359 FLOAT NOT NULL, component_360 FLOAT NOT NULL,
    component_361 FLOAT NOT NULL, component_362 FLOAT NOT NULL, component_363 FLOAT NOT NULL, component_364 FLOAT NOT NULL,
    component_365 FLOAT NOT NULL, component_366 FLOAT NOT NULL, component_367 FLOAT NOT NULL, component_368 FLOAT NOT NULL,
    component_369 FLOAT NOT NULL, component_370 FLOAT NOT NULL, component_371 FLOAT NOT NULL, component_372 FLOAT NOT NULL,
    component_373 FLOAT NOT NULL, component_374 FLOAT NOT NULL, component_375 FLOAT NOT NULL, component_376 FLOAT NOT NULL,
    component_377 FLOAT NOT NULL, component_378 FLOAT NOT NULL, component_379 FLOAT NOT NULL, component_380 FLOAT NOT NULL,
    component_381 FLOAT NOT NULL, component_382 FLOAT NOT NULL, component_383 FLOAT NOT NULL, component_384 FLOAT NOT NULL,
    component_385 FLOAT NOT NULL, component_386 FLOAT NOT NULL, component_387 FLOAT NOT NULL, component_388 FLOAT NOT NULL,
    component_389 FLOAT NOT NULL, component_390 FLOAT NOT NULL, component_391 FLOAT NOT NULL, component_392 FLOAT NOT NULL,
    component_393 FLOAT NOT NULL, component_394 FLOAT NOT NULL, component_395 FLOAT NOT NULL, component_396 FLOAT NOT NULL,
    component_397 FLOAT NOT NULL, component_398 FLOAT NOT NULL, component_399 FLOAT NOT NULL, component_400 FLOAT NOT NULL,
    component_401 FLOAT NOT NULL, component_402 FLOAT NOT NULL, component_403 FLOAT NOT NULL, component_404 FLOAT NOT NULL,
    component_405 FLOAT NOT NULL, component_406 FLOAT NOT NULL, component_407 FLOAT NOT NULL, component_408 FLOAT NOT NULL,
    component_409 FLOAT NOT NULL, component_410 FLOAT NOT NULL, component_411 FLOAT NOT NULL, component_412 FLOAT NOT NULL,
    component_413 FLOAT NOT NULL, component_414 FLOAT NOT NULL, component_415 FLOAT NOT NULL, component_416 FLOAT NOT NULL,
    component_417 FLOAT NOT NULL, component_418 FLOAT NOT NULL, component_419 FLOAT NOT NULL, component_420 FLOAT NOT NULL,
    component_421 FLOAT NOT NULL, component_422 FLOAT NOT NULL, component_423 FLOAT NOT NULL, component_424 FLOAT NOT NULL,
    component_425 FLOAT NOT NULL, component_426 FLOAT NOT NULL, component_427 FLOAT NOT NULL, component_428 FLOAT NOT NULL,
    component_429 FLOAT NOT NULL, component_430 FLOAT NOT NULL, component_431 FLOAT NOT NULL, component_432 FLOAT NOT NULL,
    component_433 FLOAT NOT NULL, component_434 FLOAT NOT NULL, component_435 FLOAT NOT NULL, component_436 FLOAT NOT NULL,
    component_437 FLOAT NOT NULL, component_438 FLOAT NOT NULL, component_439 FLOAT NOT NULL, component_440 FLOAT NOT NULL,
    component_441 FLOAT NOT NULL, component_442 FLOAT NOT NULL, component_443 FLOAT NOT NULL, component_444 FLOAT NOT NULL,
    component_445 FLOAT NOT NULL, component_446 FLOAT NOT NULL, component_447 FLOAT NOT NULL, component_448 FLOAT NOT NULL,
    component_449 FLOAT NOT NULL, component_450 FLOAT NOT NULL, component_451 FLOAT NOT NULL, component_452 FLOAT NOT NULL,
    component_453 FLOAT NOT NULL, component_454 FLOAT NOT NULL, component_455 FLOAT NOT NULL, component_456 FLOAT NOT NULL,
    component_457 FLOAT NOT NULL, component_458 FLOAT NOT NULL, component_459 FLOAT NOT NULL, component_460 FLOAT NOT NULL,
    component_461 FLOAT NOT NULL, component_462 FLOAT NOT NULL, component_463 FLOAT NOT NULL, component_464 FLOAT NOT NULL,
    component_465 FLOAT NOT NULL, component_466 FLOAT NOT NULL, component_467 FLOAT NOT NULL, component_468 FLOAT NOT NULL,
    component_469 FLOAT NOT NULL, component_470 FLOAT NOT NULL, component_471 FLOAT NOT NULL, component_472 FLOAT NOT NULL,
    component_473 FLOAT NOT NULL, component_474 FLOAT NOT NULL, component_475 FLOAT NOT NULL, component_476 FLOAT NOT NULL,
    component_477 FLOAT NOT NULL, component_478 FLOAT NOT NULL, component_479 FLOAT NOT NULL, component_480 FLOAT NOT NULL,
    component_481 FLOAT NOT NULL, component_482 FLOAT NOT NULL, component_483 FLOAT NOT NULL, component_484 FLOAT NOT NULL,
    component_485 FLOAT NOT NULL, component_486 FLOAT NOT NULL, component_487 FLOAT NOT NULL, component_488 FLOAT NOT NULL,
    component_489 FLOAT NOT NULL, component_490 FLOAT NOT NULL, component_491 FLOAT NOT NULL, component_492 FLOAT NOT NULL,
    component_493 FLOAT NOT NULL, component_494 FLOAT NOT NULL, component_495 FLOAT NOT NULL, component_496 FLOAT NOT NULL,
    component_497 FLOAT NOT NULL, component_498 FLOAT NOT NULL, component_499 FLOAT NOT NULL, component_500 FLOAT NOT NULL,
    component_501 FLOAT NOT NULL, component_502 FLOAT NOT NULL, component_503 FLOAT NOT NULL, component_504 FLOAT NOT NULL,
    component_505 FLOAT NOT NULL, component_506 FLOAT NOT NULL, component_507 FLOAT NOT NULL, component_508 FLOAT NOT NULL,
    component_509 FLOAT NOT NULL, component_510 FLOAT NOT NULL, component_511 FLOAT NOT NULL, component_512 FLOAT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES Students(id)
);


